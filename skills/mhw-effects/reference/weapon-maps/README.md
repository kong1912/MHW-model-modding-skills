# Vanilla Weapon Effect Maps

One page per weapon class: which effect plays on which move, projectile or state, and what each effect file is made of. Use it to pick the record to change **before** opening the EFX Editor.

| Class | Page | Class | Page |
|---|---|---|---|
| `wp00` Great Sword (`two`) | [wp00-great-sword.md](wp00-great-sword.md) | `wp07` Gunlance (`gun`) | [wp07-gunlance.md](wp07-gunlance.md) |
| `wp01` Sword and Shield (`one`) | [wp01-sword-and-shield.md](wp01-sword-and-shield.md) | `wp08` Switch Axe (`saxe`) | [wp08-switch-axe.md](wp08-switch-axe.md) |
| `wp02` Dual Blades (`sou`) | [wp02-dual-blades.md](wp02-dual-blades.md) | `wp09` Charge Blade (`caxe`) | [wp09-charge-blade.md](wp09-charge-blade.md) |
| `wp03` Long Sword (`swo`) | [wp03-long-sword.md](wp03-long-sword.md) | `wp10` Insect Glaive (`rod`) + kinsects (`mus`) | [wp10-insect-glaive.md](wp10-insect-glaive.md) |
| `wp04` Hammer (`ham`) | [wp04-hammer.md](wp04-hammer.md) | `wp11` Bow (`bow`) | [wp11-bow.md](wp11-bow.md) |
| `wp05` Hunting Horn (`hue`) | [wp05-hunting-horn.md](wp05-hunting-horn.md) | `wp12` Heavy Bowgun (`hbg`) | [wp12-heavy-bowgun.md](wp12-heavy-bowgun.md) |
| `wp06` Lance (`lan`) | [wp06-lance.md](wp06-lance.md) | `wp13` Light Bowgun (`lbg`) | [wp13-light-bowgun.md](wp13-light-bowgun.md) |

## How Far to Trust a Line

| Tag | Meaning here |
|---|---|
| `[measured]` | Read from the unpacked game files: call ID, record, bone, effect path, clip number, frame, projectile link, colours, lifetimes |
| `[inferred]` | Our reading of names, numbers or order, mostly **move names of attack clips**. Check with a marker test before building on it |
| `[wiki]` | Taken from the community clip list (Switch Axe only) |
| `[untested]` | Needs an in-game look |

Nothing on these pages was tested in game unless it says `[confirmed in game]`. Frames are clip frames as stored in the `.lmt`.

## How to Read a Record

- **Call ID -> record -> `.efx`**: a move's clip fires an ID at a frame; every record with that ID plays.
- **ID `0` / "code"**: no clip names it. Game code starts the record by group and record number (states, charge levels, buffs, trails). The files do not say when.
- **Shell**: projectiles and explosions name group + record ID themselves, with no call ID.
- **Bone** `-1` = the effect's own entries choose the joint; `30` right hand, `47` left hand, `200` / `201` weapon bones, `8` is used by ground-contact dust.
- **sN** = EPV colour slot set in the table. It beats the colour inside the `.efx` for entries that point at that slot.

## Same in (Almost) Every Class `[measured]`

| Group | What it plays |
|---|---|
| `G0` / `G1` (ID `5950`, code) | `wpNN_skill_000`, the weapon-skill glow, in all 14 classes (Frostcraft on Sword and Shield) |
| `G50` (ID `0` or `5950` / `5951`) | `cm_hm_drop_000/001` drops, in all 14 classes |
| ID `3301` (group `1010`, `1020`, `1030` or `1033`) | Claw attack: `cm_claw_wp_000`, in the 12 classes other than the bowguns; `3300` / `3302` next to it are the class's own flash |
| `G1500` (IDs `5996`-`5999`) | Whetstone sparks and dust, in the 11 blade classes |
| `G2500` (code) | Blade trail in Sword and Shield, Dual Blades, Long Sword, Switch Axe, Charge Blade, Insect Glaive. Gunlance and Bow use the number for other effects; Great Sword, Hammer, Horn and Lance have no `G2500` |
| `cm/cm_hm/ground/*` | Shared ground dust. Never edit these files for one weapon: re-point the record in a private table |

A large part of the records in every class is started by code or by projectiles, not by clips. "No clip calls it" is therefore normal, not a sign of an unused effect.

Regenerate the raw facts with [scripts/weapon_effect_map](../../../../scripts/README.md).
