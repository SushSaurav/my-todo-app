FILEPATH = "todos.txt"


def get_todos(filepath = FILEPATH):
    """"Read a Text File and
    Returns the List of to-do items.
    """

    with open(filepath, "r") as file_local:
        todos_local = file_local.readlines()
    return todos_local

def write_todos(todos_arg, filepath = FILEPATH):
    """ Write a To-Do item list to a text file """
    with open(filepath, "w") as file:
        file.writelines(todos_arg)

if __name__ == "__main__":
    print(get_todos())