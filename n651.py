def visit_counter():
    visits = 0
    unique_users = set()
    while True:
        login = input()
        if login == "0":
            break 
        visits += 1
        unique_users.add(login)
        print(visits, len(unique_users))
visit_counter()