"""Built-in keyword profiles for focused commercial lead monitoring."""

from __future__ import annotations

import re

PRIMOVEZO_LEAD_KEYWORDS: tuple[tuple[str, str], ...] = (
    ("ecommerce", "meklēju interneta veikalu"),
    ("ecommerce", "vajag interneta veikalu"),
    ("ecommerce", "interneta veikala izstrāde"),
    ("ecommerce", "interneta veikala izveide"),
    ("ecommerce", "e-veikala izstrāde"),
    ("ecommerce", "e-veikala izveide"),
    ("ecommerce", "meklēju e-komercijas platformu"),
    ("ecommerce", "e-komercijas platforma"),
    ("ecommerce", "e-komercijas risinājums"),
    ("ecommerce", "Shopify alternatīva"),
    ("ecommerce", "WooCommerce alternatīva"),
    ("ecommerce", "migrācija no Shopify"),
    ("ecommerce", "migrācija no WooCommerce"),
    ("ecommerce", "gribu atvērt veikalu"),
    ("ecommerce", "gribu izveidot e-veikalu"),
    ("ecommerce", "vēlos izveidot interneta veikalu"),
    ("ecommerce", "kā izveidot interneta veikalu"),
    ("ecommerce", "kur izveidot e-veikalu"),
    ("ecommerce", "izveidot savu internetveikalu"),
    ("ecommerce", "meklēju mājaslapas izstrādātāju"),
    ("ecommerce", "kurš taisa e-veikalus"),
    ("ecommerce", "mājaslapa ar e-veikalu"),
    ("ecommerce", "mājaslapa ar maksājumiem"),
    ("ecommerce", "pāriet no Mozello"),
    ("ecommerce", "mainīt e-veikala platformu"),
    ("ecommerce", "pārcelt interneta veikalu"),
)


# Broader Latvian discovery queries for finding useful ecommerce conversations,
# not just posts that already contain explicit buying-intent wording.
_BASE_DISCOVERY_KEYWORDS: tuple[tuple[str, str], ...] = (
    ("discovery", "Shopify"),
    ("discovery", "WooCommerce"),
    ("discovery", "Mozello"),
    ("discovery", "Etsy"),
    ("discovery", "interneta veikala platforma"),
    ("discovery", "e-veikala platforma"),
    ("discovery", "veikala platforma"),
    ("discovery", "interneta veikals"),
    ("discovery", "internetveikals"),
    ("discovery", "e-komercija"),
    ("discovery", "e-veikals"),
    ("discovery", "pārdot internetā"),
    ("discovery", "veikals internetā"),
    ("discovery", "online veikals"),
    ("discovery", "sākt pārdot internetā"),
    ("discovery", "pārdot preces internetā"),
    ("discovery", "pārdot savus produktus"),
    ("discovery", "sākt tirgot internetā"),
    ("discovery", "tirdzniecība internetā"),
    ("discovery", "savs interneta veikals"),
    ("discovery", "internetveikalu"),
    ("discovery", "e-veikalu"),
    ("discovery", "e veikals"),
    ("discovery", "internetveikala"),
    ("discovery", "Shopify cenas"),
    ("discovery", "Shopify izmaksas"),
    ("discovery", "Shopify pārāk dārgs"),
    ("discovery", "Shopify problēmas"),
    ("discovery", "WooCommerce problēmas"),
    ("discovery", "Mozello ierobežojumi"),
    ("discovery", "Etsy komisijas"),
    ("discovery", "mozello.lv"),
    ("discovery", "mozello.com"),
    ("discovery", "shopify.com"),
)


# Social search APIs match whole words and support no prefix wildcard, so every
# case form of the store nouns is searched explicitly ("veikals" is a
# second-declension noun; the genitive plural equals the accusative singular).
STORE_NOUN_STEMS: tuple[str, ...] = ("e-veikal", "internetveikal", "interneta veikal")
STORE_NOUN_ENDINGS: tuple[str, ...] = ("s", "a", "am", "u", "ā", "i", "iem", "us", "os")


def store_noun_forms(stem: str) -> tuple[str, ...]:
    """Return every singular and plural case form of a "-veikals" noun stem."""
    return tuple(stem + ending for ending in STORE_NOUN_ENDINGS)


def _with_store_noun_forms(
    keywords: tuple[tuple[str, str], ...],
    *,
    existing: tuple[tuple[str, str], ...],
) -> tuple[tuple[str, str], ...]:
    seen = {query.casefold() for _, query in (*existing, *keywords)}
    added: list[tuple[str, str]] = []
    for stem in STORE_NOUN_STEMS:
        for form in store_noun_forms(stem):
            if form.casefold() not in seen:
                seen.add(form.casefold())
                added.append(("discovery", form))
    return (*keywords, *added)


PRIMOVEZO_DISCOVERY_KEYWORDS: tuple[tuple[str, str], ...] = _with_store_noun_forms(
    _BASE_DISCOVERY_KEYWORDS,
    existing=PRIMOVEZO_LEAD_KEYWORDS,
)


# Matches Mozello and Shopify in any written form: plain names, domains
# (mozello.lv, shopify.com), hashtags, inflections and Latvian phonetic
# spellings such as "Šopifajs".
_PLATFORM_MENTION = re.compile(r"m[o0]zell|(?:sh|š|s)opif", re.IGNORECASE)


def mentions_watched_platform(*texts: str | None) -> bool:
    """Return True when any text mentions Mozello or Shopify in any form."""
    return any(text and _PLATFORM_MENTION.search(text) for text in texts)
