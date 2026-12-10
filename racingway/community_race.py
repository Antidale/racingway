def get_cr_details():
    return CommunityRaceDetails(
        flags="OA1:quest_monsterqueen/2:quest_monsterking OB1:quest_traderat/2:quest_tradepink OC1:quest_forge/group_a:1/group_b:1 OD1:collect_ki12/2:quest_magma/3:quest_pass/group_c:all/do_all:crystal OE1:collect_boss20/2:quest_giant/group_c:all/do_all:game Kmain/summon/miab:below/nofree/latedark/force:hook/unweighted/start:legend Pchests Crelaxed/nofree/nogiant/j:abilities/nekkie/nodupes/bye Tpro Sstandard/no:apples Bmaybe/nofree/no:waterhag,fabulgauntlet,mirrorcecil,karate,kingqueen/chaosburn Etoggle Xobjbonus:12/kicheckbonus:5/maxmulti:300 Gwarp/life/sylph/backrow Qmsgspeedfix -kit:better -kit2:archer -kit3:exit -noadamants -spoon -smith:super",
        flagsLink="https://alpha.ff4fe.com/make?flags=cBQAC8PkBABBRVQARpAAHIgAKgF-TFQAFwAMACQLMIAAGgAcACSAwwh1oAQAIHMEAAoBAAAEwKAUQAAEYAAGAFQdPsXAD",
        host="alpha",
        name="Tsunami Open"
    )

class CommunityRaceDetails():
    def __init__(self, flags, flagsLink, host, name):
        self.flags = flags
        self.flagsLink = flagsLink
        self.host = host
        self.name = name