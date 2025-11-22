def clean_users(users):
    clean_list = []

    for user in users:
        # remove users with empty name
        if not user.get("name"):
            continue

        # remove duplicates from lists
        user["friends"] = list(set(user.get("friends", [])))
        user["liked_pages"] = list(set(user.get("liked_pages", [])))

        clean_list.append(user)

    return clean_list


def map_pages_to_users(users, pages):
    # create dictionary for ID → Name
    page_map = {p["id"]: p["name"] for p in pages}

    for user in users:
        mapped_pages = []
        for pid in user["liked_pages"]:
            if pid in page_map:
                mapped_pages.append(page_map[pid])
        user["liked_pages"] = mapped_pages

    return users
