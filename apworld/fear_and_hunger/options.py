from dataclasses import dataclass

from Options import Choice, DeathLink, DefaultOnToggle, OptionCounter, OptionSet, PerGameCommonOptions, Range, Toggle


class Goal(Choice):
    """
    endings: reach endings (see Endings Required and Required Endings).
    genocide: kill every creature of the dungeon at least once, over all your runs: the 33 creatures of the
              bestiary and the 21 bosses. Endings are then only checks.
              Press F7 in the game to see how many are left.
    """
    display_name = "Goal"
    option_endings = 0
    option_genocide = 1
    default = 0


class EndingsRequired(Range):
    """
    How many different endings you must reach to finish your goal (goal: endings).
    Endings A, B, C, D and S count (Ending E and the per-character S endings are checks only). S only exists in
    the game's Hard mode, A and C do not: pick the game difficulty of each run accordingly.
    Several runs are allowed in one multiworld: checks and unlocks carry over, your inventory does not.
    """
    display_name = "Endings Required"
    range_start = 1
    range_end = 5
    default = 1


class RequiredEndings(OptionSet):
    """
    Specific endings you must reach to finish your goal, for example ["A", "S"].
    Leave empty to use Endings Required (any endings) instead.
    Valid values: A, B, C, D, S (Ending E is a check, not a goal). S only exists in the game's Hard mode, A and C
    do not, so they need different runs.
    """
    display_name = "Required Endings"
    valid_keys = {"A", "B", "C", "D", "S"}
    default = frozenset()


class AutoReleaseCollect(DefaultOnToggle):
    """
    When your goal is complete, the game also asks the server to release your remaining items to your
    friends (!release) and to give you everything that is left for you (!collect).
    Works when the server allows it (release / collect mode "enabled", "goal" or "auto").
    """
    display_name = "Release And Collect On Goal"


class RandomizeKeys(Choice):
    """
    Key items (Small keys, 2F key, Rope, Cube of depths, Maps...).
    off: keys stay where the game puts them; picking one up sends a check.
    extra: same, and the multiworld can also send you keys: each received key is given once, when it
           arrives (not again in later runs). No key logic needed.
    full: keys only come from the multiworld (their usual spot gives nothing but its check) and every
          received key is given back at the start of each run. Strict key logic. When you are the only
          player of the multiworld, you start with the 7 Small keys of level 1 (the seed could not be
          generated otherwise).
    """
    display_name = "Randomize Keys"
    option_off = 0
    option_extra = 1
    option_full = 2
    alias_false = 0
    alias_true = 2
    default = 1


class FloorAccess(Choice):
    """
    Parts of the dungeon need an access item from the multiworld. Without it, you are sent back as soon as
    you try to move there (falls and cutscenes included; ending sequences are never locked).
    off: everything is open.
    per_part: 4 items - Access: Part 2, Access: Part 3, Access: Ma'habre, Access: End.
    per_floor: 11 items - Access: Level 2 ... Access: Level 10, Access: Ma'habre, Access: Ancient city.
    """
    display_name = "Floor Access"
    option_off = 0
    option_per_part = 1
    option_per_floor = 2
    alias_false = 0
    alias_true = 1
    default = 1


class SkillChecks(DefaultOnToggle):
    """
    Learning a skill is a check (20 skills: Steal, Dash, Lockpicking, Fast attack...), by reading its scroll or
    at a Hexen table for a Lesser soul. The scrolls then count for the logic and spawn once per run, like weapons.
    """
    display_name = "Skill Checks"


class TroopChecks(DefaultOnToggle):
    """
    The first victory against each enemy group (about 140) is a check, on top of the bestiary
    (first victory against each creature), bosses, zones, key items and endings.
    """
    display_name = "Enemy Group Checks"


class Logic(Choice):
    """
    smart: deeper floors and bosses only count as reachable once enough weapons and armors are unlocked,
    so the items your friends need are not stuck behind a fight you cannot win yet.
    none: everything counts as reachable from the start.
    """
    display_name = "Logic"
    option_smart = 0
    option_none = 1
    default = 0


class LogicDifficulty(Choice):
    """
    How much gear the smart logic expects before sending you deeper.
    relaxed: a lot of gear (new players). normal: balanced. strict: little gear (experienced players).
    """
    display_name = "Logic Difficulty"
    option_relaxed = 0
    option_normal = 1
    option_strict = 2
    default = 1


class SpawnMode(Choice):
    """
    Where unlocked weapons and armors appear in each run.
    vanilla_tables: at the depth where the normal game places them (items only found in random loot use by_depth).
    by_depth: anywhere, but strong items are more likely deeper.
    anywhere: any depth, pure chaos.
    """
    display_name = "Spawn Mode"
    option_vanilla_tables = 0
    option_by_depth = 1
    option_anywhere = 2
    default = 0


class EnemyShuffle(Choice):
    """
    Swaps enemy groups with each other for the whole multiworld (the sprite on the map stays the same).
    off: normal enemies.
    mobs_only: normal enemies are swapped with each other.
    mobs_and_bosses: bosses can show up as normal enemies and the other way around.
    chaos: same as mobs_and_bosses for now. Companion and end-game fights only happen on some routes or in some
           difficulties, so an enemy group sent there could never be fought: they are never swapped.
    """
    display_name = "Enemy Shuffle"
    option_off = 0
    option_mobs_only = 1
    option_mobs_and_bosses = 2
    option_chaos = 3
    default = 0


class WeaponShuffle(Choice):
    """
    Shuffles weapons and armors (quest weapons, cursed weapons, bows, disguises and special armors excluded).
    off: normal.
    swap_stats: every weapon or armor keeps its name and look but gets the stats of another one.
    swap_items: picking up or starting with a weapon or armor gives another one instead.
    """
    display_name = "Weapon Shuffle"
    option_off = 0
    option_swap_stats = 1
    option_swap_items = 2
    default = 0


class EndingsHoldProgression(Toggle):
    """If off, ending checks only hold filler, so nobody waits on you finishing an ending."""
    display_name = "Endings Hold Progression"


class TrapPercentage(Range):
    """
    Percentage of your filler items (supplies) replaced by traps. Your friends trigger them when they find
    them: you suffer the effect as soon as you are free on the map (never during a cutscene or a dialogue).
    0 = no traps.
    """
    display_name = "Trap Percentage"
    range_start = 0
    range_end = 100
    default = 15


class TrapWeights(OptionCounter):
    """
    How often each trap is picked (0 = never).
    Bleeding, Poison, Infection, Parasites: the status effect (cured as in the normal game).
    Phobia: a random phobia. Hunger: one member of your party, picked at random, loses 30 hunger.
    Fear: you lose mind.
    Torch out: your lit torch dies down (if it is not lit, you lose a Torch instead, if you have one).
    """
    display_name = "Trap Weights"
    valid_keys = {"Bleeding", "Poison", "Infection", "Parasites", "Phobia", "Hunger", "Fear", "Torch out"}
    min = 0
    max = 100
    default = {"Bleeding": 3, "Poison": 3, "Infection": 2, "Parasites": 2, "Phobia": 1,
               "Hunger": 6, "Fear": 3, "Torch out": 3}


class FearAndHungerDeathLink(DeathLink):
    """
    When you die (game over), everyone with Death Link on dies too; when one of them dies, you get a game over.
    """


class RecruitChecks(DefaultOnToggle):
    """
    Recruiting each companion is a check (8: the Girl, Cahara, D'arce, Enki, Ragnvaldr, Le'garde, Nas'hrah,
    Moonless). Your starting character does not count.
    """
    display_name = "Recruit Checks"


class MarriageCheck(Toggle):
    """
    Creating a Marriage at a blood circle is a check. It never holds anything important for anyone
    (the ritual is too situational for the logic).
    """
    display_name = "Marriage Check"


class GirlChecks(DefaultOnToggle):
    """
    Giving the Girl away is a check, once for each kind of place (5): feeding her to the human hydra, trading her
    to the Pocketcat, sacrificing her at a ritual circle, throwing her to the God of the Depths, giving her to
    the Lady of the Moon. She can be given only once a run, so these take several runs: they never hold anything
    important for anyone.
    """
    display_name = "Girl Checks"


class CookingChecks(Toggle):
    """
    Cooking each dish for the first time is a check: the 7 recipes from cookbooks, plus grilling raw meat and
    salmonsnake meat at a campfire.
    """
    display_name = "Cooking Checks"


class CraftingChecks(Toggle):
    """
    Crafting each recipe for the first time is a check (19: alchemy vials, torch, cloth fragment, disguises,
    Pinecone pig...). The recipe book must be unlocked when it is one of your unlocks.
    """
    display_name = "Crafting Checks"


class TradesRequireUnlock(DefaultOnToggle):
    """
    Trades with characters and merchants (for example the floor 6 dweller who sells an Explosive vial for coins)
    only give their real result once it is unlocked. Otherwise you get a basic item instead.
    Off: trades always give their real result, except weapons and armors.
    """
    display_name = "Trades Require Unlock"


class CookingRequiresUnlock(Toggle):
    """
    Cooking (cookbook recipes and the campfire) only gives the real dish once it is unlocked.
    Off: cooking always gives the real dish.
    """
    display_name = "Cooking Requires Unlock"


class AlchemyRequiresUnlock(DefaultOnToggle):
    """
    Alchemy and crafting recipes whose result is one of your unlocks can only be made once it is unlocked.
    Off: crafting always gives the real result.
    """
    display_name = "Alchemy Requires Unlock"


class Hardcore(Toggle):
    """
    Sets every difficulty option to its hardest value, whatever the rest of this file says:
    logic_difficulty strict, randomize_keys full, floor_access per_floor, spawn_mode anywhere,
    enemy_shuffle chaos, weapon_shuffle swap_items, and trades, cooking and alchemy all require the unlock.
    Every run must also be played in Terror & Starvation or Hard mode, your choice for each run (the game warns
    you otherwise). Goal, checks, traps and Death Link are not changed.
    """
    display_name = "Hardcore"


@dataclass
class FearAndHungerOptions(PerGameCommonOptions):
    goal: Goal
    endings_required: EndingsRequired
    required_endings: RequiredEndings
    auto_release_collect: AutoReleaseCollect
    randomize_keys: RandomizeKeys
    floor_access: FloorAccess
    troop_checks: TroopChecks
    skill_checks: SkillChecks
    logic: Logic
    logic_difficulty: LogicDifficulty
    spawn_mode: SpawnMode
    enemy_shuffle: EnemyShuffle
    weapon_shuffle: WeaponShuffle
    endings_hold_progression: EndingsHoldProgression
    trap_percentage: TrapPercentage
    trap_weights: TrapWeights
    recruit_checks: RecruitChecks
    marriage_check: MarriageCheck
    girl_checks: GirlChecks
    cooking_checks: CookingChecks
    crafting_checks: CraftingChecks
    trades_require_unlock: TradesRequireUnlock
    cooking_requires_unlock: CookingRequiresUnlock
    alchemy_requires_unlock: AlchemyRequiresUnlock
    hardcore: Hardcore
    death_link: FearAndHungerDeathLink
