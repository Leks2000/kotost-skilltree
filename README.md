# Kotost Skill Tree 0.7.2

In a fresh world, mine ore, catch fish or cook food to earn your first profession point. Press **O** to see how far you are from the next one. Right-click a skill to pin it. **Next step** centres the next available node on its shortest path. Left-click to learn, drag to move and scroll to zoom.

![Following a route through the miner branch](docs/miner-route.png)

## Install

1. Use Horizon for Minecraft 26.3, build `0a875da91dbb0fdcb7ba8c42c11341aa229af51a`. Native mixins require this exact build. Keep a backup of your world and configuration before upgrading.
2. Install [Kotost Gems 0.2.0](https://github.com/horizon-rust/horizon-mods/blob/main/mods/kotost_gems.toml) and the [Skill Tree release](https://github.com/Leks2000/kotost-skilltree/releases/tag/v0.7.2) on the server and each client. The launcher compiles native code locally with your account's permissions. Do not install a second copy in a profile that already embeds the tree.
3. Keep `config/kotost_skilltree_players.txt` when upgrading. The server stores learned skills, specialization choices and progress there by player ID. Jewelry is stored with the world. Remove equipped jewelry and empty quivers before uninstalling.

## How progression works

The map has 748 nodes. Each of the ten professions earns its own points, with 40 available by default. The first three starting classes you choose are your main professions. Most numerical bonuses from side professions scale to 33%. The game spends matching points first, then general points, then two spare points from other professions.

* **Mastery** opens after ten nodes in a profession, including its starting class. Choose one of two specializations. The first choice is free. Switching costs one matching profession point or one general point and requires confirmation.
* **Synergies** shows 13 combinations. A nearby player with a different leading profession gives +10% progress and +5% mining speed within 16 blocks by default. This stacks for up to three partners.
* **J** opens the jewelry screen. Equip rings, a necklace or a quiver. The mod includes 19 craftable accessories. Use an anvil to combine an item and a gem. A vacucite clears the sockets.
* **Alchemy** works with brewing stands. Experiment heals two health points when drinking a potion. Persistent Toxin adds duration to harmful effects on crafted splash and lingering potions. This edition does not require the separate alchemy workstation.

Use `/skilltree` to open the map or `/skilltree gems` to inspect held equipment and profession progress. The server creates `config/kotost_skilltree.txt` on first use. Set `xp_buy = 1` to enable the old XP purchase option. Operators can reset their own allocation or grant themselves test points.

## Source and credits

The [sdk folder](sdk/BUILD.md) contains the source for this release. The older 0.2 project and its original build tools are retained for reference. The server and client exchange skill and item state through Horizon custom payloads. There is no external service.

Based on [Passive Skill Tree 0.6.14a](https://www.curseforge.com/minecraft/mc-mods/passive-skill-tree) by Daripher. Horizon port by Kotost Games under [GPL-3.0-or-later](LICENSE). See [credits and changes](sdk/NOTICE.md) and [test coverage](tests/README.md).
