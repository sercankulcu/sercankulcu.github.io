---
title: 'Building a Pencil Catalog'
date: 2025-04-30
description: "Setting up a pencil catalog: one entry per variant, fixed ID numbers, exact imprints, separate brand and maker fields, date ranges and photos named by number."
permalink: /pencils/2025/04/building-a-pencil-catalog/
category: collecting
tags:
   - collecting
---

A pencil collection becomes much more useful once it is cataloged. Without a catalog, a drawer full of pencils is still enjoyable, but every comparison depends on memory, and once the collection reaches dozens or hundreds of objects, small differences in ferrules, imprints, grade marks, packaging and country statements begin to blur. A good catalog answers basic questions quickly: which variants do I own, which are duplicates, when did I buy them and for how much, which one is still unsharpened, and which photographs belong to which object?

## What Counts as One Entry

The first decision is what counts as one entry. I catalog distinct variants rather than model names. If two pencils share brand and model but differ in ferrule, imprint, country marking, end treatment, grade typography or packaging, they get separate entries. Otherwise important historical differences disappear inside one generic row: "Dixon Ticonderoga No. 2" is not enough if the collection holds versions made in different countries with different ferrules, erasers or company markings.

Every object needs a unique catalog number, and it is better if the number means nothing. A plain sequence such as P0001, P0002 and P0003 outlasts clever codes, because company names, dates and classifications change as research improves. Once assigned, the number never changes. Brand names can be corrected and dates narrowed, but the number remains the fixed link between the physical pencil, its photographs, its notes and its purchase record.

## The Core Fields

The basic fields are manufacturer, brand, model, model number, grade, country of manufacture, barrel shape, colour, finish, ferrule or end type, eraser colour, acquisition date, source, quantity, condition and notes. Several of them should be kept apart even when they look similar. A pencil can carry one company's brand while being made by another, and ownership can change while the name stays the same, so manufacturer and brand get separate columns. "Noris" and "120" are different kinds of information too, and one name may have carried several numbers over the years.

Grade deserves a controlled field rather than a note, so that HB, 2B, No. 2, F, copying and coloured cores can later be filtered. I record exactly what is printed: a pencil marked "No. 2" stays No. 2 even though it is broadly comparable to HB. Country also needs precision, because the brand's home country, the manufacturer's country and the country printed on the barrel are not always the same. A German-owned brand may well be made in Indonesia or Mexico.

Shape works best as a short fixed list: hexagonal, round, triangular, semi-hexagonal, carpenter, oval, jumbo. Length and diameter are worth measuring for unusual pencils, which are otherwise hard to tell apart in photographs, and length means factory length, so a sharpened pencil should be marked as such. Core diameter matters for drawing pencils, since a standard writing core and a thick artist core can carry the same grade and behave very differently.

## The Imprint and the Details

For vintage pencils the barrel imprint is one of the most important fields. I transcribe it exactly, with capitals, punctuation, grade symbols, trademark signs and unusual spacing, because small wording changes can mark different production periods. "MADE IN U.S.A." and "USA" look equivalent in a casual description but may not be. It helps to keep both a normalised name for sorting and the exact transcription as evidence.

Ferrules deserve more than "metal". I note finish, colour, stripe pattern, approximate length, crimp style and whether the ferrule looks original. Eraser colours are best kept simple, such as pink, red, white, black or green, because ageing changes them and fine colour names do not compare well. Untipped pencils need a field for the rear end: exposed wood, dipped, painted cap, rounded or plain cut. Finish should record surface as well as colour, since glossy yellow and matte yellow are different observations.

Condition should be descriptive rather than emotional. "Unsharpened, minor lacquer rub near grade stamp, ferrule clean, eraser hardened" tells another collector far more than "excellent condition", and a score such as 8/10 means little unless the scale is defined. Sharpening status gets its own field because it affects both value and research use. My categories are unsharpened, factory sharpened, user sharpened, partly used and stub.

## Boxes, Sources and Dates

Packaging deserves its own record. A dozen box may carry dating evidence the pencils lack: barcode, address, copyright line, distributor, country statement and grade list. Boxes and pencils should be linked but not assumed inseparable, since a loose pencil can end up in the wrong box decades later, and the catalog should say when a pairing is uncertain.

For acquisitions I record date, seller or source, price, shipping if relevant, and whether the pencil came alone or in a lot. For lots, the total price can sit at the lot level while each pencil gets an estimated share. Source should be specific: "eBay" is far less useful than seller, country, listing title and date. Provenance matters more than many collectors expect, because a pencil from the closing stock of a stationery shop has a history that an identical loose pencil bought online does not.

Dates should separate the known from the estimated. Fields such as `date_from`, `date_to` and `date_confidence` let a pencil that is probably from the 1970s be recorded as 1970–1979 rather than forced into a single year. The evidence for the estimate, such as logo style, company address, packaging, ferrule design or a catalog listing, belongs next to it, and references should be traceable: a book, catalog year, archive, auction record or manufacturer page, never just "seen online". If the manufacturer is unknown, the field should say so. A plausible guess has a way of becoming accepted fact later.

## Objects, Models and Places

It helps to separate facts about the object from facts about the model. "This pencil has a chipped ferrule" belongs to the object; "this model was introduced in 1952" belongs to the model. With two linked tables, one for physical objects and one for models or variants, twelve examples of the same model do not need twelve copies of the same history. The object table holds number, condition, acquisition, location and photographs; the model table holds manufacturer, history, known date range, references and variant descriptions.

Location becomes important as the collection grows. A code such as CAB1-D2-BOX4 finds a pencil faster than "office drawer". Duplicates stay in the catalog, since they are useful for testing, trading and comparison, but quantity must be explicit. Ordinary modern stock can share one entry with a quantity, while rare examples get individual numbers.

Photographs should be named after the catalog number: `P0042-front.jpg`, `P0042-imprint.jpg`, `P0042-ferrule.jpg`. Such names stay meaningful even if the identification later changes, unlike phone names such as IMG_5831.jpg. For ordinary pencils I like at least a full-length and an imprint image; important vintage variants also get ferrule, end, point, box and scale photographs.

Spelling needs rules as well. If one row says "Faber Castell", another "Faber-Castell" and a third "A.W. Faber Castell", filters stop working. Historical names should still be kept where they reflect genuinely different company identities, so standardising should not erase history. Tags such as school, advertising, copying, drafting, carpenter or regional cover groups that cut across manufacturers, and a free-text notes field remains useful for the unusual detail, as long as it does not swallow information that deserves its own column.

## Software and What the Catalog Gives Back

A spreadsheet is enough for many collections: portable, easy to sort and free of special software. A relational database pays off for larger ones, where one manufacturer links to many brands, one model to many variants and one purchase to many objects. Still, the structure matters more than the software, and a plain spreadsheet with disciplined entries beats an elegant database full of inconsistent ones. Whatever the tool, keep versioned backups and make sure the data can be exported to open formats such as CSV or JSON, because programs disappear and years of entries should not disappear with them.

The catalog pays for itself in practical ways. Searching by model number, imprint, ferrule and country before buying prevents duplicate purchases, especially when a seller has photographed a familiar pencil from an unfamiliar side. Sorting by grade shows that a drawing range is missing 3H; sorting by period shows which decade is absent from a model's history. It can also expose bias, as when a collection that feels international turns out to come mostly from three countries.

A modern pencil needs only a short entry: number, brand, model, grade, country, shape, end type, condition, quantity, date, location and photographs. A vintage or unusual one deserves more, including the exact imprint, a date range with evidence, measurements, packaging, provenance and references. The catalog should grow with the collection rather than becoming so demanding that entries stop being made, because consistency is worth more than completeness. After a few years it starts to show patterns that no single pencil reveals, such as production changes, regional habits, shifts in packaging and gaps in the archive. At that point it is no longer paperwork attached to the collection but the part that explains how everything else is related.
