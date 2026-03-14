#To do list

tasks = []           # Makes an empty list to store the tasks in.

def add_task():
    print('What task would you like to add?') 
    added_task = input()

    if added_task: 
        added_task = added_task.strip()                # This function adds a task to the list
        tasks.append(added_task)
        print(f'Task added: {added_task}')
    


def view_task():

    for index, task in enumerate(tasks):
        print(f'{index + 1}. {task}')               # This function shows the tasks in the list

    if not tasks: 
        print('There are no tasks')

def delete_task():
    view_task()
    print('What task would like you like to delete?')       # This function deletes a task from the list
    chosen_task = int(input())
    tasks.pop(chosen_task - 1)
    print(f'Task deleted: {chosen_task}')


while True:
    print('1. View Tasks')
    print('2. Add Task')
    print('3. Delete Task')
    print('4. Quit')

    choice = input("Your choice: ")             # This is the loop that keeps the program running until the user decides to quit, and shows the menu options

    if choice == '1': 
        view_task()
    elif choice == '2':
        add_task()
    elif choice == '3':
        delete_task()
    elif choice == '4':
        break








    