from dfhack_remote import SyncDFHackClient

with SyncDFHackClient() as client:
    print("Dwarf Fortress", client.core.get_df_version().value)
    print("DFHack", client.core.get_version().value)
