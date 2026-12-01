READ = 1 << 0
WRITE = 1 << 1
DELETE = 1 << 2
MANAGE_USERS = 1 << 3

PERMISSIONS = {
    "читання": READ,
    "запис": WRITE,
    "видалення": DELETE,
    "керування користувачами": MANAGE_USERS,
}

ROLES = {
    "адміністратор": READ | WRITE | DELETE | MANAGE_USERS,
    "редактор": READ | WRITE,
    "переглядач": READ,
}

role_name = input(
    "Введіть роль (адміністратор, редактор, переглядач): "
).strip().lower()

if role_name not in ROLES:
    print("Помилка: невідома роль.")
else:
    user_permissions = ROLES[role_name]

    print(f"Роль: {role_name}")
    print(f"Бітова маска прав: {user_permissions:04b}")

    print("Права доступу:")
    for permission_name, permission_mask in PERMISSIONS.items():
        access_granted = bool(user_permissions & permission_mask)
        print(f"{permission_name.capitalize()}: {access_granted}")

    requested_permission = input(
        "Введіть право для перевірки: "
    ).strip().lower()

    requested_mask = PERMISSIONS.get(requested_permission)

    if requested_mask is None:
        print("Помилка: невідоме право доступу.")
    else:
        access_granted = bool(user_permissions & requested_mask)
        print(f"Доступ дозволено: {access_granted}")
