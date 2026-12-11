#!/usr/bin/env python3
"""Offline, deterministic catalog audit. The input file is never modified."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
import statistics
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple


ALIASES = {
    "sku": ["sku", "variant sku", "reference", "référence", "product sku"],
    "title": ["title", "name", "nom", "product name", "product_name"],
    "gtin": ["gtin", "gtin upc ean or isbn", "ean", "ean13", "upc", "barcode", "barcodes", "variant barcode", "code barres"],
    "weight": ["weight", "weight unit", "weight kg", "weight g", "weight value grams", "variant grams", "poids", "poids kg", "poids g"],
    "weight_unit": ["weight unit for display", "unit of weight", "weight uom", "unité poids", "unite poids"],
    "length": ["length", "length unit", "packed product length", "longueur", "depth", "profondeur", "length cm", "depth cm"],
    "width": ["width", "width unit", "packed product width", "largeur", "width cm"],
    "height": ["height", "height unit", "packed product height", "hauteur", "height cm"],
    "dimension_unit": ["packed product dimension unit", "dimension unit", "unité dimensions", "unite dimensions"],
    "product_key": ["url handle", "handle", "id", "product id", "product_id", "id product", "id_product", "product code"],
    "variant_key": ["variant id", "variant_id", "variation id", "variation_id", "id product attribute", "id_product_attribute"],
    "product_type": ["product type", "product_type", "type", "categories", "category", "catégories", "categorie"],
    "slug": ["url handle", "handle", "slug", "url_key", "friendly url", "url rewritten", "url réécrite"],
    "seo_title": ["seo title", "meta title", "meta_title", "meta title fr"],
    "seo_description": ["seo description", "meta description", "meta_description", "meta description fr"],
    "image": ["product image url", "image src", "images", "base_image", "image urls", "image url"],
    "price": ["price", "regular price", "price tax excluded", "price tax included", "prix"],
    "parent": ["parent", "parent sku", "parent_sku", "_super_products_sku"],
}

PROFILE_SIGNATURES = {
    "format_profile_a": {"url handle", "title", "sku", "barcodes", "option1 name", "option1 value"},
    "format_profile_a_legacy": {"handle", "title", "variant sku", "variant barcode", "option1 value"},
    "format_profile_b": {"id", "type", "sku", "name", "regular price", "categories", "images"},
    "format_profile_c": {"sku", "store view code", "attribute set code", "product type", "name", "url key"},
    "format_profile_d_import": {"product id", "active 0 1", "name", "categories x y z", "price tax excluded", "reference"},
}

CONTACT_PATTERNS = [
    r"(^| )customer( |$)",
    r"(^| )client( |$)",
    r"(^| )email( |$)",
    r"(^| )e mail( |$)",
    r"(^| )phone( |$)",
    r"telephone",
    r"(^| )prenom( |$)",
    r"(^| )adresse( |$)",
    r"billing",
    r"shipping address",
    r"adresse livraison",
    r"adresse facturation",
]

EXPLICIT_CUSTOMER_NAME_PATTERNS = [
    r"(^| )nom (du )?client( |$)",
    r"(^| )nom (de l )?acheteur( |$)",
    r"(^| )customer name( |$)",
    r"(^| )client name( |$)",
    r"(^| )buyer name( |$)",
]

# Same-severity findings are ordered by migration impact, not alphabetically.
# Lower values are handled first; unlisted review signals follow at rank 90.
BUSINESS_PRIORITY = {
    "ORPHAN_VARIANT": 10,
    "DUPLICATE_SKU": 11,
    "DUPLICATE_VARIANT_OPTIONS": 12,
    "INCONSISTENT_VARIANT_OPTIONS": 13,
    "PARENT_WITHOUT_SELLABLE_VARIANT": 14,
    "GTIN_SCIENTIFIC_NOTATION": 20,
    "GTIN_DECIMAL_SEPARATOR": 21,
    "INVALID_GTIN_FORMAT": 22,
    "INVALID_GTIN_CHECK_DIGIT": 23,
    "DUPLICATE_SLUG": 30,
    "NON_POSITIVE_PRICE": 31,
}

ISSUE_META = {
    "PRIVACY_COLUMN": ("blocking", "identifiers", "The audit cannot safely proceed with customer data.", "Remove customer columns and export the product catalog again."),
    "FORMAT_FIELD_UNAVAILABLE": ("info", "logistics", "This check cannot run because the field is absent from this file format.", "Obtain a complementary export or provide an explicit column mapping."),
    "MISSING_SKU": ("blocking", "identifiers", "A row without a SKU cannot be matched reliably during migration.", "Assign or recover the source SKU; do not invent it during the audit."),
    "MISSING_TITLE": ("review", "content_seo", "A product without a title is hard to identify and publish.", "Recover the source title or confirm that the row only carries secondary media."),
    "MISSING_GTIN": ("review", "identifiers", "A missing identifier can break matching with channels, labels or partners.", "Recover the identifier from the system of record or mark it as not applicable."),
    "GTIN_SCIENTIFIC_NOTATION": ("blocking", "identifiers", "Spreadsheet notation can irreversibly alter identifier digits.", "Re-export the column as text from the source system."),
    "GTIN_LEADING_ZERO_LOSS_SUSPECTED": ("review", "identifiers", "A shortened numeric identifier may have lost a leading zero in a spreadsheet.", "Compare with the source system or a barcode scan; do not prepend a zero automatically."),
    "GTIN_WHITESPACE": ("review", "identifiers", "Hidden spaces can make two identical identifiers compare as different values.", "Confirm the source value, then trim whitespace in a separate correction file."),
    "GTIN_DECIMAL_SEPARATOR": ("blocking", "identifiers", "A decimal suffix is not part of a GTIN and often indicates spreadsheet damage.", "Re-export as text and verify the original identifier."),
    "INVALID_GTIN_FORMAT": ("blocking", "identifiers", "An invalid length or character set prevents reliable identifier matching.", "Verify the exact value in the source system."),
    "INVALID_GTIN_CHECK_DIGIT": ("blocking", "identifiers", "The check digit does not validate the identifier structure.", "Verify the full identifier against the source label or system."),
    "GTIN_RESTRICTED_PREFIX": ("review", "identifiers", "GS1 reserves this range for restricted circulation; it may be valid only in its defined environment.", "Confirm the allocation and intended circulation with the responsible GS1 Member Organisation."),
    "DUPLICATE_SKU": ("blocking", "identifiers", "Normalized duplicate SKUs make product and variant matching ambiguous.", "Choose the authoritative record and resolve the collision before import."),
    "DUPLICATE_GTIN": ("review", "identifiers", "A repeated GTIN can be intentional for variants or a collision requiring review.", "Confirm whether the shared identifier is intentional before changing anything."),
    "SKU_SCAN_RISK": ("review", "identifiers", "Ambiguous or hard-to-scan SKU characters can increase label and picking errors.", "Review the SKU with warehouse and label users; preserve it until a governed change is approved."),
    "MISSING_WEIGHT": ("review", "logistics", "Missing weight prevents a complete shipping-data handoff.", "Measure or recover the packed weight from the source of truth."),
    "INVALID_WEIGHT": ("review", "logistics", "A non-positive or non-numeric weight cannot be used for shipping checks.", "Verify the value and unit in the source system."),
    "MISSING_DIMENSION": ("review", "logistics", "Missing packed dimensions prevent a complete volumetric comparison.", "Measure or recover the packed dimension; do not estimate it."),
    "INVALID_DIMENSION": ("review", "logistics", "A non-positive or non-numeric dimension cannot support packing checks.", "Verify the value and unit in the source system."),
    "MIXED_WEIGHT_UNITS": ("review", "logistics", "Mixed units in one column can create large shipping errors after import.", "Normalize units in a correction copy after confirming every row's unit."),
    "MIXED_DECIMAL_SEPARATORS": ("review", "logistics", "Mixed decimal separators can be parsed differently by import tools.", "Normalize the separator in a correction copy after confirming the locale."),
    "WEIGHT_OUTLIER": ("review", "logistics", "A weight far from the median of its product type may be a unit or entry error.", "Check the value against the packed product; this is a heuristic, not proof of error."),
    "VOLUMETRIC_WEIGHT_GAP": ("review", "logistics", "A large gap between actual and calculated volumetric weight can change shipping treatment.", "Review packed measurements using the merchant-provided divisor; no tariff is inferred."),
    "DUPLICATE_SLUG": ("blocking", "content_seo", "Duplicate URL keys cannot map cleanly to distinct product pages.", "Choose distinct destination URLs and document redirects."),
    "DUPLICATE_TITLE": ("review", "content_seo", "Duplicate titles make product review and destination-page matching harder.", "Confirm whether products are distinct and enrich titles only from approved source data."),
    "MISSING_SEO_TITLE": ("review", "content_seo", "The explicit SEO title field is empty in this export.", "Confirm whether the destination fallback is acceptable or provide an approved title."),
    "MISSING_SEO_DESCRIPTION": ("review", "content_seo", "The explicit SEO description field is empty in this export.", "Confirm whether the destination fallback is acceptable or provide approved copy."),
    "MISSING_MAIN_IMAGE": ("review", "content_seo", "No main image is present for this product in the available image column.", "Recover the approved main image URL or file reference."),
    "NON_POSITIVE_PRICE": ("blocking", "content_seo", "A zero or negative price can prevent or distort publication.", "Confirm whether the product is intentionally free or inactive; otherwise correct the source price."),
    "MOJIBAKE": ("review", "content_seo", "Broken character encoding produces visibly corrupted storefront text.", "Return to the UTF-8 source and correct the encoding, not individual glyphs."),
    "DUPLICATE_VARIANT_OPTIONS": ("blocking", "variants", "Two variants with the same option values cannot be distinguished reliably.", "Resolve the duplicate combination in the source catalog."),
    "MISSING_VARIANT_OPTION": ("review", "variants", "A variant without its option value cannot be reconstructed completely.", "Recover the missing option from the source catalog."),
    "INCONSISTENT_VARIANT_OPTIONS": ("blocking", "variants", "Variants of one product use inconsistent option names.", "Align the product's option structure in the source system."),
    "ORPHAN_VARIANT": ("blocking", "variants", "A variant row has no usable parent or product key.", "Recover and verify the parent relationship before import."),
    "PARENT_WITHOUT_SELLABLE_VARIANT": ("blocking", "variants", "The parent has variants but none has both a SKU and a positive price.", "Confirm which variants should be sellable and restore their required data."),
}

FR_LABELS = {"identifiers": "Identifiants", "logistics": "Logistique", "variants": "Variantes", "content_seo": "Contenu et SEO", "blocking": "bloquant", "review": "à revoir", "info": "information"}
EN_LABELS = {"identifiers": "Identifiers", "logistics": "Logistics", "variants": "Variants", "content_seo": "Content and SEO"}

FR_TEXT = {
    "PRIVACY_COLUMN": ("L'audit ne peut pas traiter des données client.", "Retirer les colonnes client et réexporter le catalogue."),
    "FORMAT_FIELD_UNAVAILABLE": ("Ce contrôle est impossible car le champ est absent du format.", "Obtenir un export complémentaire ou fournir un mapping explicite."),
    "MISSING_SKU": ("Une ligne sans SKU ne peut pas être rapprochée de façon fiable.", "Récupérer le SKU source sans l'inventer."),
    "MISSING_TITLE": ("Un produit sans titre est difficile à identifier et publier.", "Récupérer le titre source ou confirmer qu'il s'agit d'une ligne média."),
    "MISSING_GTIN": ("L'identifiant absent peut rompre les rapprochements avec canaux ou étiquettes.", "Récupérer l'identifiant source ou documenter qu'il ne s'applique pas."),
    "GTIN_SCIENTIFIC_NOTATION": ("La notation scientifique peut avoir altéré les chiffres de l'identifiant.", "Réexporter la colonne comme texte depuis la source."),
    "GTIN_LEADING_ZERO_LOSS_SUSPECTED": ("Un identifiant raccourci a peut-être perdu un zéro initial.", "Comparer avec la source ou scanner l'étiquette ; ne rien préfixer automatiquement."),
    "GTIN_WHITESPACE": ("Des espaces invisibles peuvent fausser les rapprochements.", "Confirmer la source puis retirer les espaces dans le fichier de correction."),
    "GTIN_DECIMAL_SEPARATOR": ("Un suffixe décimal n'appartient pas au GTIN et signale souvent un dommage de tableur.", "Réexporter comme texte et vérifier l'identifiant source."),
    "INVALID_GTIN_FORMAT": ("La longueur ou les caractères empêchent un rapprochement fiable.", "Vérifier la valeur exacte dans le système source."),
    "INVALID_GTIN_CHECK_DIGIT": ("La clé de contrôle ne valide pas la structure de l'identifiant.", "Vérifier l'identifiant complet sur la source ou l'étiquette."),
    "GTIN_RESTRICTED_PREFIX": ("GS1 réserve cette plage à une circulation restreinte.", "Confirmer l'allocation et le périmètre avec l'organisation GS1 responsable."),
    "DUPLICATE_SKU": ("Des SKU identiques après normalisation rendent le rapprochement ambigu.", "Choisir l'enregistrement de référence et résoudre la collision avant import."),
    "DUPLICATE_GTIN": ("Un GTIN répété peut être volontaire entre variantes ou constituer une collision.", "Confirmer le partage avant toute modification."),
    "SKU_SCAN_RISK": ("Des caractères ambigus ou difficiles à lire augmentent le risque d'erreur sur les étiquettes.", "Faire valider le SKU par les équipes logistiques avant tout changement gouverné."),
    "MISSING_WEIGHT": ("Le poids absent empêche une reprise complète des données d'expédition.", "Mesurer ou récupérer le poids emballé depuis la source de vérité."),
    "INVALID_WEIGHT": ("Un poids non numérique ou non positif est inutilisable pour l'expédition.", "Vérifier la valeur et l'unité dans la source."),
    "MISSING_DIMENSION": ("Une dimension emballée absente empêche la comparaison volumétrique.", "Mesurer ou récupérer la dimension sans l'estimer."),
    "INVALID_DIMENSION": ("Une dimension non numérique ou non positive est inutilisable.", "Vérifier la valeur et l'unité dans la source."),
    "MIXED_WEIGHT_UNITS": ("Des unités mélangées peuvent créer de forts écarts après import.", "Confirmer chaque unité puis normaliser une copie de correction."),
    "MIXED_DECIMAL_SEPARATORS": ("Des séparateurs décimaux mélangés peuvent être interprétés différemment.", "Confirmer la locale puis normaliser une copie de correction."),
    "WEIGHT_OUTLIER": ("Un poids très éloigné de la médiane de son type peut signaler une erreur d'unité ou de saisie.", "Contrôler le produit emballé ; ce signal reste une heuristique."),
    "VOLUMETRIC_WEIGHT_GAP": ("Un fort écart entre poids réel et volumétrique peut modifier le traitement transport.", "Revoir les mesures avec le diviseur fourni ; aucun tarif n'est déduit."),
    "DUPLICATE_SLUG": ("Des URL dupliquées ne peuvent pas désigner proprement deux pages produit.", "Choisir des URL distinctes et documenter les redirections."),
    "DUPLICATE_TITLE": ("Des titres dupliqués compliquent la revue produit et le rapprochement des pages.", "Confirmer que les produits sont distincts avant d'enrichir les titres."),
    "MISSING_SEO_TITLE": ("Le champ de titre SEO explicite est vide dans cet export.", "Confirmer le repli de destination ou fournir un titre approuvé."),
    "MISSING_SEO_DESCRIPTION": ("Le champ de meta description explicite est vide dans cet export.", "Confirmer le repli de destination ou fournir un texte approuvé."),
    "MISSING_MAIN_IMAGE": ("Aucune image principale n'est disponible pour ce produit.", "Récupérer l'image principale approuvée."),
    "NON_POSITIVE_PRICE": ("Un prix nul ou négatif peut empêcher ou fausser la publication.", "Confirmer gratuité ou inactivité ; sinon corriger le prix source."),
    "MOJIBAKE": ("Un mauvais encodage produit un texte visiblement corrompu.", "Repartir de la source UTF-8 au lieu de corriger les glyphes un à un."),
    "DUPLICATE_VARIANT_OPTIONS": ("Deux variantes aux mêmes options ne peuvent pas être distinguées.", "Résoudre la combinaison dupliquée dans le catalogue source."),
    "MISSING_VARIANT_OPTION": ("Une variante sans valeur d'option ne peut pas être reconstruite complètement.", "Récupérer l'option depuis la source."),
    "INCONSISTENT_VARIANT_OPTIONS": ("Les variantes d'un produit utilisent des noms d'options incohérents.", "Aligner la structure d'options dans la source."),
    "ORPHAN_VARIANT": ("La variante n'a aucun parent ou identifiant produit exploitable.", "Récupérer et vérifier la relation parent avant import."),
    "PARENT_WITHOUT_SELLABLE_VARIANT": ("Le parent n'a aucune variante avec SKU et prix positif.", "Confirmer les variantes vendables et restaurer leurs données requises."),
}


def normalize_header(value: str) -> str:
    value = unicodedata.normalize("NFKD", value or "")
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", " ", value.casefold()).strip()


NORMALIZED_ALIASES = {field: [normalize_header(v) for v in values] for field, values in ALIASES.items()}


def detect_delimiter(sample: str) -> str:
    try:
        return csv.Sniffer().sniff(sample, delimiters=",;\t").delimiter
    except csv.Error:
        counts = {d: sample.count(d) for d in (",", ";", "\t")}
        return max(counts, key=counts.get)


def load_rows(path: Path) -> Tuple[List[str], List[Dict[str, str]], str]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        sample = handle.read(16384)
        handle.seek(0)
        delimiter = detect_delimiter(sample)
        reader = csv.DictReader(handle, delimiter=delimiter)
        headers = list(reader.fieldnames or [])
        rows = [{k: (v or "") for k, v in row.items()} for row in reader]
    return headers, rows, delimiter


def detect_profile(headers: Sequence[str]) -> Optional[str]:
    normalized = {normalize_header(h) for h in headers}
    scores = [(len(signature & normalized) / len(signature), name) for name, signature in PROFILE_SIGNATURES.items()]
    score, name = max(scores)
    return name if score >= 0.6 else None


def resolve_columns(headers: Sequence[str], mapping_path: Optional[Path]) -> Dict[str, str]:
    normalized = {normalize_header(h): h for h in headers}
    resolved: Dict[str, str] = {}
    for field, aliases in NORMALIZED_ALIASES.items():
        for alias in aliases:
            if alias in normalized:
                resolved[field] = normalized[alias]
                break
    if mapping_path:
        supplied = json.loads(mapping_path.read_text(encoding="utf-8"))
        if not isinstance(supplied, dict):
            raise ValueError("mapping must be a JSON object")
        for field, actual in supplied.items():
            if field not in ALIASES or actual not in headers:
                raise ValueError("invalid mapping: %s -> %s" % (field, actual))
            resolved[field] = actual
    return resolved


def option_columns(headers: Sequence[str]) -> Tuple[List[str], List[str]]:
    names, values = [], []
    for header in headers:
        norm = normalize_header(header)
        if re.search(r"(^| )option\d* name$", norm) or re.search(r"^attribute \d+ name$", norm):
            names.append(header)
        elif re.search(r"(^| )option\d* value$", norm) or re.search(r"^attribute \d+ value s$", norm) or norm in {"taille", "size", "couleur", "color"}:
            values.append(header)
    return names, values


def value(row: Dict[str, str], columns: Dict[str, str], field: str) -> str:
    return (row.get(columns.get(field, ""), "") or "").strip()


def parse_number(raw: str) -> Optional[float]:
    cleaned = raw.strip().replace(" ", "").replace("\u00a0", "").replace(",", ".")
    try:
        number = float(cleaned)
        return number if math.isfinite(number) else None
    except ValueError:
        return None


def gtin_check_digit(body: str) -> int:
    total = sum(int(ch) * (3 if position % 2 else 1) for position, ch in enumerate(reversed(body), start=1))
    return (10 - total % 10) % 10


def valid_gtin_check_digit(gtin: str) -> bool:
    return bool(re.fullmatch(r"\d{8}|\d{12}|\d{13}|\d{14}", gtin)) and gtin_check_digit(gtin[:-1]) == int(gtin[-1])


def extract_gtin(raw: str) -> str:
    first = raw.split(";")[0].strip()
    return re.sub(r"^(gtin|ean|upc):", "", first, flags=re.I).strip()


def normalized_sku(raw: str) -> str:
    return re.sub(r"\s+", "", raw).casefold()


def normalized_reference(raw: str) -> str:
    return raw.strip().casefold()


def restricted_gtin(gtin: str) -> bool:
    if len(gtin) == 8:
        return gtin.startswith(("0", "2"))
    if len(gtin) == 12:
        return gtin.startswith("2") or gtin.startswith("4") or gtin.startswith("0000000")
    if len(gtin) in (13, 14):
        core = gtin[-13:]
        return core.startswith("02") or core.startswith("04") or core[:2] in {str(i) for i in range(20, 30)} or core.startswith("0000000")
    return False


def add_issue(issues: List[Dict[str, Any]], code: str, row: Optional[int], field: Optional[str], raw: str = "") -> None:
    severity, domain, why, action = ISSUE_META[code]
    if code == "FORMAT_FIELD_UNAVAILABLE":
        domain = {"sku": "identifiers", "gtin": "identifiers", "title": "content_seo"}.get(field or "", "logistics")
    issues.append({"code": code, "severity": severity, "domain": domain, "row": row, "field": field, "value": raw, "why_important": why, "proposed_action": action, "migration_block": severity == "blocking"})


def sku_scan_risk(raw: str) -> bool:
    ambiguous = ("O" in raw.upper() and "0" in raw) or ("I" in raw.upper() and "1" in raw)
    return ambiguous or bool(re.search(r"[^A-Za-z0-9._-]", raw)) or len(raw) > 40


def audit_file(path: Path, locale: str = "fr", mapping_path: Optional[Path] = None, volumetric_divisor: Optional[float] = None) -> Dict[str, Any]:
    headers, rows, delimiter = load_rows(path)
    fingerprint = "sha256:%s" % hashlib.sha256(path.read_bytes()).hexdigest()[:16]
    normalized_headers = {header: normalize_header(header) for header in headers}
    contact_headers = [
        header
        for header, normalized in normalized_headers.items()
        if any(re.search(pattern, normalized) for pattern in CONTACT_PATTERNS)
    ]
    explicit_customer_names = [
        header
        for header, normalized in normalized_headers.items()
        if any(re.search(pattern, normalized) for pattern in EXPLICIT_CUSTOMER_NAME_PATTERNS)
    ]
    bare_names = [header for header, normalized in normalized_headers.items() if normalized in {"nom", "name"}]
    privacy = list(dict.fromkeys(explicit_customer_names + contact_headers + (bare_names if contact_headers else [])))
    if privacy:
        issues: List[Dict[str, Any]] = []
        for header in privacy:
            add_issue(issues, "PRIVACY_COLUMN", None, header)
        return build_report(locale, fingerprint, rows, delimiter, {}, None, [], issues, True, volumetric_divisor)

    columns = resolve_columns(headers, mapping_path)
    profile = detect_profile(headers)
    if profile == "format_profile_c" and "sku" in columns and "product_key" not in columns:
        columns["product_key"] = columns["sku"]
    option_names, option_values = option_columns(headers)
    issues: List[Dict[str, Any]] = []
    checks = []
    for field in ["sku", "title", "gtin", "weight", "length", "width", "height"]:
        if field in columns:
            checks.append({"field": field, "status": "run", "reason": None})
        else:
            checks.append({"field": field, "status": "unavailable_in_format", "reason": "column_absent"})
            add_issue(issues, "FORMAT_FIELD_UNAVAILABLE", None, field)

    by_sku: Dict[str, List[int]] = defaultdict(list)
    by_gtin: Dict[str, List[int]] = defaultdict(list)
    product_rows: Dict[str, List[Tuple[int, Dict[str, str]]]] = defaultdict(list)
    number_separators: Dict[str, set[str]] = defaultdict(set)
    weights_by_type: Dict[str, List[Tuple[int, float]]] = defaultdict(list)
    explicit_units = set()
    inline_units = set()

    parent_reference_keys: Dict[str, str] = {}
    if profile == "format_profile_b":
        for row in rows:
            if value(row, columns, "product_type").casefold() == "variation":
                continue
            product_id = value(row, columns, "product_key")
            sku = value(row, columns, "sku")
            canonical_key = product_id or sku
            if product_id:
                parent_reference_keys[normalized_reference(product_id)] = canonical_key
                parent_reference_keys[normalized_reference("id:" + product_id)] = canonical_key
            if sku:
                parent_reference_keys[normalized_reference(sku)] = canonical_key

    for row_number, row in enumerate(rows, start=2):
        row_type = value(row, columns, "product_type").casefold()
        parent = value(row, columns, "parent")
        if profile == "format_profile_b" and row_type == "variation":
            key = parent_reference_keys.get(normalized_reference(parent), "")
        else:
            key = value(row, columns, "product_key") or parent
        if key:
            product_rows[key].append((row_number, row))
        title = value(row, columns, "title")
        sku = value(row, columns, "sku")
        if "sku" in columns:
            if not sku:
                add_issue(issues, "MISSING_SKU", row_number, "sku")
            else:
                by_sku[normalized_sku(sku)].append(row_number)
                if sku_scan_risk(sku):
                    add_issue(issues, "SKU_SCAN_RISK", row_number, "sku", sku)
        if "title" in columns and not title and not key:
            add_issue(issues, "MISSING_TITLE", row_number, "title")

        raw_gtin = row.get(columns.get("gtin", ""), "") or ""
        if "gtin" in columns:
            if not raw_gtin:
                add_issue(issues, "MISSING_GTIN", row_number, "gtin")
            else:
                gtin = extract_gtin(raw_gtin)
                if re.fullmatch(r"\d+(?:\.\d+)?(?:[eE][+-]?\d+)", gtin):
                    add_issue(issues, "GTIN_SCIENTIFIC_NOTATION", row_number, "gtin", raw_gtin)
                elif re.fullmatch(r"\d+[.,]0+", gtin):
                    add_issue(issues, "GTIN_DECIMAL_SEPARATOR", row_number, "gtin", raw_gtin)
                elif raw_gtin != raw_gtin.strip():
                    add_issue(issues, "GTIN_WHITESPACE", row_number, "gtin", raw_gtin)
                elif re.fullmatch(r"\d{7}|\d{11}", gtin):
                    add_issue(issues, "GTIN_LEADING_ZERO_LOSS_SUSPECTED", row_number, "gtin", raw_gtin)
                elif not re.fullmatch(r"\d{8}|\d{12}|\d{13}|\d{14}", gtin):
                    add_issue(issues, "INVALID_GTIN_FORMAT", row_number, "gtin", raw_gtin)
                elif not valid_gtin_check_digit(gtin):
                    add_issue(issues, "INVALID_GTIN_CHECK_DIGIT", row_number, "gtin", raw_gtin)
                else:
                    by_gtin[gtin].append(row_number)
                    if restricted_gtin(gtin):
                        add_issue(issues, "GTIN_RESTRICTED_PREFIX", row_number, "gtin", raw_gtin)

        weight_raw = value(row, columns, "weight")
        if "weight" in columns:
            if not weight_raw:
                add_issue(issues, "MISSING_WEIGHT", row_number, "weight")
            else:
                inline_match = re.fullmatch(r"\s*([+-]?\d+(?:[.,]\d+)?)\s*(g|kg)\s*", weight_raw, flags=re.I)
                if inline_match:
                    parsed = parse_number(inline_match.group(1))
                    inline_units.add(inline_match.group(2).casefold())
                else:
                    parsed = parse_number(weight_raw)
                if parsed is None or parsed <= 0:
                    add_issue(issues, "INVALID_WEIGHT", row_number, "weight", weight_raw)
                else:
                    weights_by_type[value(row, columns, "product_type") or "__all__"].append((row_number, parsed))
                if "," in weight_raw:
                    number_separators["weight"].add("comma")
                if "." in weight_raw:
                    number_separators["weight"].add("dot")
        unit = value(row, columns, "weight_unit").casefold()
        if unit:
            explicit_units.add(unit)

        dimensions = []
        for field in ("length", "width", "height"):
            if field not in columns:
                dimensions.append(None)
                continue
            raw = value(row, columns, field)
            parsed = parse_number(raw) if raw else None
            dimensions.append(parsed)
            if not raw:
                add_issue(issues, "MISSING_DIMENSION", row_number, field)
            elif parsed is None or parsed <= 0:
                add_issue(issues, "INVALID_DIMENSION", row_number, field, raw)
        actual = parse_number(weight_raw) if weight_raw else None
        if volumetric_divisor and actual and all(d and d > 0 for d in dimensions):
            volumetric = dimensions[0] * dimensions[1] * dimensions[2] / volumetric_divisor
            if volumetric > 0 and max(actual, volumetric) / min(actual, volumetric) >= 2:
                add_issue(issues, "VOLUMETRIC_WEIGHT_GAP", row_number, "dimensions", "actual=%g;volumetric=%g" % (actual, volumetric))

        if "price" in columns:
            raw_price = value(row, columns, "price")
            price = parse_number(raw_price) if raw_price else None
            if raw_price and price is not None and price <= 0:
                add_issue(issues, "NON_POSITIVE_PRICE", row_number, "price", raw_price)
        for header, cell in row.items():
            if re.search(r"Ã.|Â.|â€|ï¿½", cell or ""):
                add_issue(issues, "MOJIBAKE", row_number, header, cell[:120])
                break
        if profile == "format_profile_b" and row_type == "variation" and not key:
            add_issue(issues, "ORPHAN_VARIANT", row_number, "parent", parent)
        elif profile != "format_profile_b" and any((row.get(header, "") or "").strip() for header in option_values) and not key:
            add_issue(issues, "ORPHAN_VARIANT", row_number, "product_key")

    for row_numbers in by_sku.values():
        if len(row_numbers) > 1:
            for row_number in row_numbers:
                add_issue(issues, "DUPLICATE_SKU", row_number, "sku")
    for row_numbers in by_gtin.values():
        if len(row_numbers) > 1:
            for row_number in row_numbers:
                add_issue(issues, "DUPLICATE_GTIN", row_number, "gtin")
    if (len(explicit_units) > 1 and profile not in {"format_profile_a", "format_profile_a_legacy"}) or len(inline_units) > 1:
        for row_number, row in enumerate(rows, start=2):
            unit_value = value(row, columns, "weight_unit")
            inline_value = value(row, columns, "weight") if re.search(r"\s(?:g|kg)\s*$", value(row, columns, "weight"), flags=re.I) else ""
            if unit_value or inline_value:
                add_issue(issues, "MIXED_WEIGHT_UNITS", row_number, "weight_unit", unit_value or inline_value)
    if number_separators["weight"] == {"comma", "dot"}:
        for row_number, row in enumerate(rows, start=2):
            raw = value(row, columns, "weight")
            if "," in raw or "." in raw:
                add_issue(issues, "MIXED_DECIMAL_SEPARATORS", row_number, "weight", raw)
    for grouped in weights_by_type.values():
        if len(grouped) >= 5:
            median = statistics.median(v for _, v in grouped)
            if median > 0:
                for row_number, numeric in grouped:
                    if numeric >= median * 10 or numeric <= median / 10:
                        add_issue(issues, "WEIGHT_OUTLIER", row_number, "weight", str(numeric))

    audit_product_groups(product_rows, columns, option_names, option_values, issues)
    audit_group_field(product_rows, columns, "slug", "DUPLICATE_SLUG", issues)
    audit_group_field(product_rows, columns, "title", "DUPLICATE_TITLE", issues)
    for grouped in product_rows.values():
        first_row = grouped[0][0]
        if "seo_title" in columns and not any(value(row, columns, "seo_title") for _, row in grouped):
            add_issue(issues, "MISSING_SEO_TITLE", first_row, "seo_title")
        if "seo_description" in columns and not any(value(row, columns, "seo_description") for _, row in grouped):
            add_issue(issues, "MISSING_SEO_DESCRIPTION", first_row, "seo_description")
        if "image" in columns and not any(value(row, columns, "image") for _, row in grouped):
            add_issue(issues, "MISSING_MAIN_IMAGE", first_row, "image")
    return build_report(locale, fingerprint, rows, delimiter, columns, profile, checks, issues, False, volumetric_divisor)


def audit_group_field(product_rows: Dict[str, List[Tuple[int, Dict[str, str]]]], columns: Dict[str, str], field: str, code: str, issues: List[Dict[str, Any]]) -> None:
    if field not in columns:
        return
    seen: Dict[str, List[int]] = defaultdict(list)
    for grouped in product_rows.values():
        for row_number, row in grouped:
            raw = value(row, columns, field)
            if raw:
                seen[raw.casefold()].append(row_number)
                break
    for row_numbers in seen.values():
        if len(row_numbers) > 1:
            for row_number in row_numbers:
                add_issue(issues, code, row_number, field)


def audit_product_groups(product_rows: Dict[str, List[Tuple[int, Dict[str, str]]]], columns: Dict[str, str], option_names: List[str], option_values: List[str], issues: List[Dict[str, Any]]) -> None:
    if not option_values:
        return
    for grouped in product_rows.values():
        titled_rows = [(row_number, value(row, columns, "title")) for row_number, row in grouped if value(row, columns, "title")]
        if len({title.casefold() for _, title in titled_rows}) > 1 and "slug" in columns:
            for row_number, _ in titled_rows:
                add_issue(issues, "DUPLICATE_SLUG", row_number, "slug")
            # The shared key has merged two products; variant comparisons would
            # be cascading symptoms, not independent evidence.
            continue
        signatures: Dict[Tuple[str, ...], List[int]] = defaultdict(list)
        name_signatures = set()
        variant_rows = []
        for row_number, row in grouped:
            signature = tuple((row.get(h, "") or "").strip().casefold() for h in option_values)
            names = tuple((row.get(h, "") or "").strip().casefold() for h in option_names)
            if any(signature):
                variant_rows.append((row_number, row))
                signatures[signature].append(row_number)
                if names:
                    name_signatures.add(names)
            elif len(grouped) > 1:
                add_issue(issues, "MISSING_VARIANT_OPTION", row_number, "variant_options")
        for row_numbers in signatures.values():
            if len(row_numbers) > 1:
                for row_number in row_numbers:
                    add_issue(issues, "DUPLICATE_VARIANT_OPTIONS", row_number, "variant_options")
        if len(name_signatures) > 1:
            for row_number, _ in variant_rows:
                add_issue(issues, "INCONSISTENT_VARIANT_OPTIONS", row_number, "variant_options")
        if len(variant_rows) > 1 and "sku" in columns and "price" in columns:
            sellable = any(value(row, columns, "sku") and (parse_number(value(row, columns, "price")) or 0) > 0 for _, row in variant_rows)
            if not sellable:
                add_issue(issues, "PARENT_WITHOUT_SELLABLE_VARIANT", grouped[0][0], "variants")


def build_report(locale: str, fingerprint: str, rows: List[Dict[str, str]], delimiter: str, columns: Dict[str, str], profile: Optional[str], checks: List[Dict[str, Any]], issues: List[Dict[str, Any]], halted: bool, divisor: Optional[float]) -> Dict[str, Any]:
    severity_order = {"blocking": 0, "review": 1, "info": 2}
    if locale == "fr":
        for item in issues:
            item["why_important"], item["proposed_action"] = FR_TEXT[item["code"]]
    issues.sort(key=lambda x: (severity_order[x["severity"]], x["row"] is None, x["row"] or 0, x["code"]))
    affected = sorted({x["row"] for x in issues if x["row"] is not None})
    block_text = {
        "identifiers": "Bloque la correspondance fiable des enregistrements." if locale == "fr" else "Blocks reliable record matching.",
        "logistics": "Bloque la validation complète des données d'expédition." if locale == "fr" else "Blocks complete shipping-data validation.",
        "variants": "Bloque la reconstruction fiable des déclinaisons." if locale == "fr" else "Blocks reliable reconstruction of product variants.",
        "content_seo": "Bloque une publication propre des pages de destination." if locale == "fr" else "Blocks clean destination-page publication.",
    }
    domains = {}
    for domain in ("identifiers", "logistics", "variants", "content_seo"):
        subset = [x for x in issues if x["domain"] == domain]
        blocking = any(x["severity"] == "blocking" for x in subset)
        if blocking:
            migration_impact = block_text[domain]
        elif subset:
            migration_impact = "À revoir avant migration." if locale == "fr" else "Review before migration."
        else:
            migration_impact = "Aucun écart détecté par les contrôles exécutés." if locale == "fr" else "No issue detected by the checks run."
        domains[domain] = {"issue_count": len(subset), "affected_rows": len({x["row"] for x in subset if x["row"] is not None}), "blocking": blocking, "migration_impact": migration_impact}
    counts = Counter(x["code"] for x in issues if x["row"] is not None)
    priorities = []
    for code, count in sorted(counts.items(), key=lambda p: (severity_order[ISSUE_META[p[0]][0]], BUSINESS_PRIORITY.get(p[0], 90), -p[1], p[0]))[:5]:
        severity, domain, why, action = ISSUE_META[code]
        if locale == "fr":
            why, action = FR_TEXT[code]
        priorities.append({"code": code, "severity": severity, "domain": domain, "affected_rows": count, "why_important": why, "proposed_action": action})
    return {"schema_version": "2.0", "source_file": "catalogue.csv", "source_fingerprint": fingerprint, "run_date": date.today().isoformat(), "locale": locale, "halted": halted, "delimiter": {",": "comma", ";": "semicolon", "\t": "tab"}.get(delimiter, "other"), "row_count": len(rows), "format_profile": profile or "unrecognized", "columns": columns, "volumetric_divisor": divisor, "checks": checks, "domain_summary": domains, "top_priorities": priorities, "issues": issues, "summary": {"issue_count": len(issues), "blocking_issue_count": sum(x["severity"] == "blocking" for x in issues), "affected_rows": len(affected), "affected_row_rate": round(100 * len(affected) / len(rows), 2) if rows else 0.0, "unavailable_check_count": sum(x["status"] == "unavailable_in_format" for x in checks)}}


def markdown_report(report: Dict[str, Any]) -> str:
    fr = report["locale"] == "fr"
    lines = ["# " + ("Rapport d'audit catalogue" if fr else "Catalog audit report"), "", "## " + ("Synthèse de décision" if fr else "Decision summary"), ""]
    if report["halted"]:
        lines.append("Analyse arrêtée : des en-têtes de données personnelles ont été détectés." if fr else "Audit stopped: personal-data headers were detected.")
    else:
        summary = report["summary"]
        if fr:
            subject = "1 ligne" if summary["affected_rows"] == 1 else "%s lignes" % summary["affected_rows"]
            verb = "comporte" if summary["affected_rows"] == 1 else "comportent"
            lines.append("%s sur %s %s au moins un écart détecté (%s %%)." % (subject, format(report["row_count"], ",").replace(",", " "), verb, ("%g" % summary["affected_row_rate"]).replace(".", ",")))
        else:
            verb = "contains" if summary["affected_rows"] == 1 else "contain"
            total_rows = "1 row" if report["row_count"] == 1 else "%s rows" % format(report["row_count"], ",")
            lines.append("%s of %s %s at least one detected issue (%g%%)." % (summary["affected_rows"], total_rows, verb, summary["affected_row_rate"]))
        lines.extend(["", "| " + ("Domaine | Lignes concernées | Bloque | Effet migration |" if fr else "Domain | Affected rows | Blocks | Migration impact |"), "|---|---:|---|---|"])
        for domain, data in report["domain_summary"].items():
            label = FR_LABELS[domain] if fr else EN_LABELS[domain]
            yes = "oui" if fr and data["blocking"] else "non" if fr else "yes" if data["blocking"] else "no"
            lines.append("| %s | %s | %s | %s |" % (label, data["affected_rows"], yes, data["migration_impact"]))
        lines.extend(["", "## " + ("Cinq corrections à traiter d'abord" if fr else "Five corrections to address first"), ""])
        if not report["top_priorities"]:
            lines.append("Aucune priorité détectée par ces contrôles." if fr else "No priority detected by these checks.")
        for index, item in enumerate(report["top_priorities"], start=1):
            count = item["affected_rows"]
            unit = ("ligne" if count == 1 else "lignes") if fr else ("row" if count == 1 else "rows")
            lines.append("%s. `%s`. %s %s. %s" % (index, item["code"], count, unit, item["proposed_action"]))
        lines.extend(["", "## " + ("Contrôles disponibles" if fr else "Available checks"), "", "| " + ("Champ | Statut |" if fr else "Field | Status |"), "|---|---|"])
        for check in report["checks"]:
            status = ("exécuté" if fr else "run") if check["status"] == "run" else ("absent du format" if fr else "unavailable in format")
            lines.append("| `%s` | %s |" % (check["field"], status))
    lines.extend(["", "## " + ("Écarts et raison métier" if fr else "Issues and business impact"), "", "| " + ("Gravité | Ligne | Domaine | Code | Pourquoi c'est important |" if fr else "Severity | Row | Domain | Code | Why it matters |"), "|---|---:|---|---|---|"])
    for item in report["issues"]:
        severity = FR_LABELS[item["severity"]] if fr else item["severity"]
        domain = FR_LABELS[item["domain"]] if fr else EN_LABELS[item["domain"]]
        lines.append("| %s | %s | %s | `%s` | %s |" % (severity, item["row"] or "", domain, item["code"], item["why_important"]))
    lines.extend(["", "conçu par Boostmyshop × Dedi Agency" if fr else "designed by Boostmyshop × Dedi Agency", "", "Pour aller plus loin : reprenez ce rapport avec l'équipe qui pilotera votre migration." if fr else "To go further: review this report with the team that will lead your migration.", ""])
    return "\n".join(lines)


def write_corrections(path: Path, report: Dict[str, Any]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["priority", "domain", "code", "severity", "row", "field", "current_value", "proposed_action", "why_important"])
        for priority, item in enumerate(report["issues"], start=1):
            writer.writerow([priority, item["domain"], item["code"], item["severity"], item["row"] or "", item["field"] or "", item["value"], item["proposed_action"], item["why_important"]])


def parse_args(argv: Optional[Sequence[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Audit a product catalog CSV without network access.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--locale", choices=("fr", "en"), default="fr")
    parser.add_argument("--mapping", type=Path)
    parser.add_argument("--volumetric-divisor", type=float, help="Merchant/carrier-provided divisor; dimensions and weight must use compatible units")
    parser.add_argument("--json", dest="json_output", type=Path)
    parser.add_argument("--markdown", dest="markdown_output", type=Path)
    parser.add_argument("--corrections", type=Path)
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = parse_args(argv)
    if args.volumetric_divisor is not None and args.volumetric_divisor <= 0:
        print("audit error: volumetric divisor must be positive", file=sys.stderr)
        return 2
    try:
        report = audit_file(args.input, args.locale, args.mapping, args.volumetric_divisor)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print("audit error: %s" % exc, file=sys.stderr)
        return 2
    markdown = markdown_report(report)
    if args.json_output:
        args.json_output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.markdown_output:
        args.markdown_output.write_text(markdown, encoding="utf-8")
    else:
        print(markdown)
    if args.corrections:
        write_corrections(args.corrections, report)
    return 3 if report["halted"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
