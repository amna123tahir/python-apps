queue = [ ("Annie", "Dancing Queen"), ("Allen", "Country Roads") ]

def show_queue(queue):
    print()

    if not queue:
        print("The queue is currently empty")
    else:
        print("Current queue:")
        print()

        for i, singer in enumerate(queue):
            name, song = singer
            print(f"{i + 1}. {name} - {song}")

    print()
    print("Options: add - next - top - remove - quit")


def prompt_for_singer():
    name = input("Name: ").strip().title()
    song = input("Song: ").strip().title()
    return name, song


def add_singer(queue):
    name, song = prompt_for_singer()

    if not name or not song:
        print("Please enter both a name and a song")
        return

    queue.append((name, song))

    print()
    print(f"Added {name} to the queue")


def next_singer(queue):
    if not queue:
        print("There is no one left in the queue!")
        return

    name, song = queue.pop(0)

    print()
    print(f"NOW UP: {name} - {song}")


def move_to_top(queue):
    if len(queue) <= 1:
        print("There are not enough singers to rearrange the queue.")
        return

    try:
        position = int(
            input("Who do you want to move to the top? Enter a number: ")
        )
    except ValueError:
        print("Please enter a valid number.")
        return

    if position < 1 or position > len(queue):
        print(f"There is no singer at position {position}.")
        return

    singer = queue.pop(position - 1)
    queue.insert(0, singer)

    name, song = singer

    print()
    print(f"Moved {name} to the top of the queue.")


def remove_singer(queue):
    name = input("Who do you want to remove? ").strip().title()

    for singer in queue:
        if singer[0] == name:
            queue.remove(singer)

            print()
            print(f"Removed {name} from the queue.")
            return

    print()
    print(f"There is no one named {name} in the queue.")


def run_app(queue):
    print("--- Welcome to Sing Out: Karaoke Queue ---")

    is_running = True

    while is_running:
        show_queue(queue)

        command = input("> ").strip().lower()

        if command == "add":
            add_singer(queue)
        elif command == "next":
            next_singer(queue)
        elif command == "top":
            move_to_top(queue)
        elif command == "remove":
            remove_singer(queue)
        elif command == "quit":
            is_running = False
            print()
            print("The queue is closed. Good night!")
        else:
            print(f"Sorry, I don't know the command '{command}'.")
run_app(queue)