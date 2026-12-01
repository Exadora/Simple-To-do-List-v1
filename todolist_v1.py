from templates_v1 import *

todo = []
markedtasks = []
menu_options = [1,2,3,4,5,6]
def at(task):
    return todo.append(task)
def rt(position):
    return todo.pop(position)
#Menu
closelogic = "N"
while closelogic == "N" or closelogic == "n":
    try:
        try:
            print(menu_nav)
            nav = int(input(nav_prompt))
        except ValueError:
            print(nav_error)
            print(seperator)
            continue
        #System
        if nav == 1:
            print(add_task_prompt)
            task = input(add_task_input)
            at(task)
            print(task_added)
            print(seperator)
        elif nav == 2:
            try:
                if len(todo) == 0:
                    print(no_tasks_available)
                    print(seperator)
                else:
                    print(choose_task)
                    for pos in range(0, len(todo)):
                        print(f"{pos} - {todo[pos]}")
                    remtask = int(input(enter_task_number))
                    if not (0 <= remtask < len(todo)):
                        print(no_task_at_position.format(remtask=remtask))
                        continue   
                    rt(remtask)
                    print(task_removed)
                print(seperator)
            except ValueError:
                print(seperator)
                print(enter_menu_numbers)
                print(seperator)
            except IndexError:
                print(seperator)
                print(no_task_at_position.format(remtask=remtask))
                print(seperator)
            continue
        elif nav == 3:
            try:
                if len(todo)==0:
                    print(no_tasks_to_clear)
                    print(seperator)
                else:
                    print(mark_done_prompt)
                    for pos in range(0, len(todo)):
                        print(f"{pos} - {todo[pos]}")
                    remtask = int(input(enter_task_number))
                    task = todo[remtask]
                    rt(remtask)
                    print(task_marked_done)
                    markedtasks.append(task)
                    print(seperator)
            except ValueError:
                    print(seperator)
                    print(enter_menu_numbers)
                    print(seperator)
            except IndexError:
                    print(seperator)
                    print(enter_menu_numbers)
                    print(seperator)
            continue
        elif nav == 4:
            try:
                if len(todo) ==0:
                    print(no_tasks_available_excl)
                    print(seperator)
                else:
                    print(all_tasks_header)
                    for tasks in todo:
                        print(tasks)
                        print(seperator)
            except ValueError:
                    print(seperator)
                    print(enter_menu_numbers)
                    print(seperator)
                    continue
        elif nav == 5:
            if len(markedtasks) == 0:
                print(no_completed_tasks)
                print(seperator)
            else:
                print(completed_count.format(count=len(markedtasks)))
                print(completed_header)
                for completed in markedtasks:
                    print(completed)
                print(seperator)
        elif nav == 6:
            try:
                print(close_confirm)
                closelogic = input(close_confirm_input)
            except ValueError:
                    print(seperator)
                    print(type_y_or_y)
                    print(seperator)
        elif not nav in menu_options:
            print(seperator)
            print(navigate_given_numbers)
            print(seperator)
    except KeyboardInterrupt:
        print(ctrl_c_message)
        continue