def request_permission(issue, suggestion):
    print("\n" + "="*30)
    print("🛡️ GENESIS PERMISSION REQUEST")
    print(f"ISSUE: {issue}")
    print(f"SUGGESTED FIX: \n{suggestion}")
    print("="*30)
    
    choice = input("Do you grant permission to apply this fix? (yes/no): ").lower()
    return choice == "yes"