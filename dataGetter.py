def getData():
    """
    Returns preset arrays of Names, Phone numbers, and Instructions.
    Does NOT use pandas or external files.
    """
    # Preset key-value pairs or just aligned lists
    names = ["Sandhya", "Sachin"]
    
    # You can update these numbers to real ones for testing
    phone_numbers = ["+6588021344","+6588021344"] 
    
    instructions = [
        "Ask about their day and mention the project update.",
        "Remind them about the meeting tomorrow at 10 AM."
    ]
    
    return names, phone_numbers, instructions
