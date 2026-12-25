def get_cr_details():
    return CommunityRaceDetails(
        flags="Merry Christmas! This flagset uses the private test server, so it can't be rolled through the bot",
        flagsLink="Merry Christmas! This flagset uses the private test server, so it can't be rolled through the bot",
        host="N/A",
        name="FBL's Christmas Flagset"
    )

class CommunityRaceDetails():
    def __init__(self, flags, flagsLink, host, name):
        self.flags = flags
        self.flagsLink = flagsLink
        self.host = host
        self.name = name