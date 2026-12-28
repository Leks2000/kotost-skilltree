# Testing Kotost Skill Tree 0.7.2

Run `python tests/audit.py` from the repository root with Python 3 and a Rust compiler supporting edition 2024. The harness extracts the skill logic from the release source, uses the embedded graph and compares its first 588 IDs and links against data/tree.json. It checks paths, prerequisites, point costs, persistence, the ranged damage ceiling and the 20 mastery choices.

Set `KOTOST_SKILL_PROBE=1` for local game diagnostics. On the first server refresh with a player, SKILLS_AUDIT exercises the decoded effects individually and checks the crafted-item descriptors and thrown-potion transformation. SKILLS_PROBE reports the parsed counts and sample results. These checks cover effect calculations, not every combination of equipment and combat events.

For a multiplayer smoke test, start two clients and a dedicated server on the same build with Gems and Skill Tree. Choose different classes. Compare diamond ore progress at three and thirty blocks of separation. Expect 8.8 and 8 points respectively. Reconnect and verify that the two players keep different allocations. Equip and remove a copper ring with J and check that exactly one ring remains. Check that a non-operator cannot grant points.
