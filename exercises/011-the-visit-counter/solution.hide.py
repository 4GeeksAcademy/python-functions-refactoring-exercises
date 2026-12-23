visits = 0


def register_visit(current_visits):
    return current_visits + 1


visits = register_visit(visits)
visits = register_visit(visits)
visits = register_visit(visits)
print(visits)  # 3
