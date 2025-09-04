# Task 4: Party Invite List
def invite_guests(invite_list, *guests, **special_notes):
    """
    Add guests to a party invite list, with optional special notes for VIPs.

    Parameters:
    invite_list: The existing list of invited guests.
    guests: Any number of guest names (strings).
    special_notes: Key-value pairs (guest=special_note).
    
    Example:
        invites = []
        invite_guests(invites, "John", "Mary", Peter="Needs wheelchair access")
        print(invites)  # ['John', 'Mary', 'Peter']
    """
    # Add all guests passed as regular arguments
    for guest in guests:
        invite_list.append(guest)
    
    # Add guests with special notes
    for guest in special_notes:
        invite_list.append(guest)

    # Return the notes if you want to use them later
    return special_notes
invites = []

notes = invite_guests(invites, "John", "Mary", Peter="Needs wheelchair access", Sarah="Vegan meal")

print("Invite list:", invites)
print("Special notes:", notes)

