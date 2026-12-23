visits = 0


def register_visit():
    visits += 1


register_visit()
register_visit()
register_visit()
print(visits)  # It should be 3
