def get_cr_details():
    return CommunityRaceDetails(
        flags="Omode:ki12,bosscollector20/req:all/win:crystal Kmain/summon/force:magma Pkey Crelaxed/abilities:j/nekkie/nodupes Twildish/mintier:3 Sshuffle/ethersell Bstandard/alt:gauntlet/whichburn/whybez Etoggle Hrandom Gwarp/life/sylph/backrow Fweighted Aagnostic Zvanilla -kit:better -kit2:freedom -noadamants -spoon -smith:super,playable",
        flagsLink="https://ff4fe.galeswift.com/make?flags=bBAcAAMYAAAAAAAAAAAAAAAAAAAABAADAASAACQAAAAAAAAAAQAYAAAYAgAhAAAAAEAJAAQAAgA0AAAAAAABCARQo",
        host="galeswift",
        name="Tomra World Tour"
    )

class CommunityRaceDetails():
    def __init__(self, flags, flagsLink, host, name):
        self.flags = flags
        self.flagsLink = flagsLink
        self.host = host
        self.name = name