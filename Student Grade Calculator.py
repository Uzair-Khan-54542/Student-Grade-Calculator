
import string
import datetime
import os

# Variable Declaration. All variables that will be used in the program.

student_name = "null" # To store student's name
father_name = "null" # To store father's name
subject_names = [] # List to store subject names
student_marks_in_subjects = [] # List to store marks of student in each subject
total_marks_in_each_subject = [] # List to store total marks of each subject
student_obtained_marks = 0.0 # variable to store sum of marks obtained by a student in
                             # each subject
total_subject_marks = 0.0 # Variable to store the sum of total marks each subject has
average = 0.0 # To store average of a student
percentage = 0.0 # To store percentage of a student
grade = " " # To store final grade of a student

system_break_check = True # Variable to make sure that data is entered before calculating grade
                          # and printing report card to escape any system break.


# All funtion definitions here

def disply_menu(): # Funtion to display menu to the user

    print("\n")
    print("-" * 30)
    print(f"Press (1) to enter marks.\nPress (2) to calculate grade.\nPress (3) to print report card.\nPress (4) to update student name.\nPress (5) to update father name.\nPress (6) to delete subject record.\nPress (7) to update subject record.\nPress (8) to clear screen.\nPress (9) to exit the system.\nPress (10) to destroy student record.\n")

def get_choice(): # Funtion to get choice of the user

    choice = int(input(f"Please select an option: "))
    return choice

def get_personal_info(): # Function to get name of student & father

    student_name = input(f"Enter student name: ")
    father_name = input(f"Enter father's name: ")
    return student_name, father_name

def check_name_in_list(sub_name, subject_names): # Function to check if subject is already entered

    print(f"Checking name in the list.\n")

    for x in subject_names:
        if sub_name.lower() in x:
            return True
        
    else:
        return False

def check_marks_range(student_marks, total_marks): # Function to check obtained marks are in 
                                                   # correct range

    print(f"Checking marks range.\n")

    if (student_marks < 0) or (student_marks > total_marks):
        return True
    
    else:
        return False


def enter_data(student_name, father_name, subject_names, student_marks_in_subjects, total_marks_in_each_subject):

    student_name, father_name = get_personal_info()
    print(f"Entering marks of \"{student_name}\" (S/O|D/O) \"{father_name}\" ")

    while True:

        system_break_check = False
        print("\n")
        sub_name = input(f"Enter subject name: ")
        check = check_name_in_list(sub_name, subject_names)
        
        if check == True:
            print(f"Subject already entered.\nEnter a new subject.")
            continue
        
        else:
            print(f"A new subject.\nEnter marks for {sub_name}.\n")
            subject_names.append(sub_name.lower())

            while True:

                student_marks = float(input(f"Obtained Marks: "))
                total_marks = float(input(f"Total Marks: "))

                check = check_marks_range(student_marks, total_marks)

                if check == True:
                    print(f"Invalid range for obtained marks.\nMarks should be in range (0 - {total_marks})")
                    continue
                
                else:
                    print(f"Check successful. Marks range is correct.\n")
                    student_marks_in_subjects.append(student_marks)
                    total_marks_in_each_subject.append(total_marks)
                    break

        while True:

            choice = input(f"Add more data? (Y/N) ")

            if choice.upper() == "Y":
                break

            elif choice.upper() == "N":
                return student_name, father_name, subject_names, student_marks_in_subjects, total_marks_in_each_subject, system_break_check

            else:
                print(f"{choice} is not accepted! Only \'Y\' or \'N\' is accepted.")
                continue

def system_break_testing(system_break_check): # Funtion to test that data is entered before grading and printing report card to avoid unnecessary breaks

    if system_break_check == True:
        return True
    
    else:
        return False


def get_grade(percentage): # Function to calculate grade of student

    match percentage:

        case g if (g > 90) and (g <= 100):
            return "A"
        case g if (g > 80) and (g <= 90):
            return "B"
        case g if (g > 70) and (g <= 80):
            return "B-"
        case g if (g > 60) and (g <= 70):
            return "C"
        case g if (g >= 50) and (g <= 60):
            return "C-"
        case g if (g < 50):
            return "F"
        case _:
            pass


def calculate_grade(student_marks_in_subjects, total_marks_in_each_subject): # Funtion to calculate grade

    temp = 0
    student_obtained_marks = 0
    total_subject_marks = 0

    for x in range(len(student_marks_in_subjects)):
        temp += 1
    
    for x in student_marks_in_subjects:
        student_obtained_marks += x

    for x in total_marks_in_each_subject:
        total_subject_marks += x

    average = student_obtained_marks / temp
    percentage = (student_obtained_marks / total_subject_marks) * 100
    grade = get_grade(percentage)

    return student_obtained_marks, total_subject_marks, average, percentage, grade

def print_report_card(student_name, father_name, subject_names, student_marks_in_subjects, total_marks_in_each_subject, student_obtained_marks, total_subject_marks ,average, percentage, grade): # Function to print the report card of a student

    sr_width = 5
    subject_name_width = 25
    obtained_marks_width = 15
    outof_marks_width = 10

    with open("report card.txt", "w") as f:

        f.write("\n\n")
        f.write("-" * 30, "\n")
        f.write(f"|{" " * 4}Student Report Card{" " * 5}|")
        f.write("\n", "-" * 30)
        
        f.write("\n")
        f.write(f"\'{student_name}\' (S/O|D/O) \'{father_name}\'\n")
        
        f.write(f"{"sr#":<{sr_width}}{"Subject Name":<{subject_name_width}}{"Obtained Marks":>{obtained_marks_width}}{"Out of":>{outof_marks_width}}\n")
        f.write("-" * 80)
        f.write("\n")

        for x in range(len(subject_names)):
            f.write(f"{x+1:<{sr_width}}{subject_names[x]:<{subject_name_width}}{student_marks_in_subjects[x]:>{obtained_marks_width}}{total_marks_in_each_subject[x]:>{outof_marks_width}}\n")

        f.write("-" * 80)
        f.write("\n")
        f.write(f"Total marks obtained: {student_obtained_marks:.2f} / {total_subject_marks:.2f}\nAverage: {average:.2f}\nPercentage: {percentage:.2f}%\nGrade: {grade}\n")

        f.write("-" * 30)

def update_student_name(): # Function to update student name

    print(f"Updating student name.\n")
    student_name = input(f"Enter updated name here: ")
    return student_name

def update_father_name(): # Function to update father's name

    print(f"Updating father's name.\n")
    father_name = input(f"Enter updated name here: ")
    return father_name

def delete_subject_record(subject_names, student_marks_in_subjects, total_marks_in_each_subject): # Funtion to delete a specific record of a subject

    while True:

        sub_name = input(f"Enter the name of subject to be deleted: ")
        check = check_name_in_list(sub_name, subject_names)

        if check == True:
            for x in range(len(subject_names)):
                if sub_name == subject_names[x]:
                    subject_names.remove(subject_names[x])
                    student_marks_in_subjects.remove(student_marks_in_subjects[x])
                    total_marks_in_each_subject.remove(total_marks_in_each_subject[x])

                    print(f"Record of \'{sub_name}\' has be deleted successfully.\n")

                    return subject_names, student_marks_in_subjects, total_marks_in_each_subject
        
        else:
            print(f"This subject is not found in the record.\nMake sure you enter a subject that is already entered.\n")
            continue

def what_to_update(): # Funtion to return the choice of the user to select which information he/she wants to update

    print(f"Press (1). to update subject name.\nPress (2). to update student marks.\nPress (3). to update out of marks.\n Press (4). to update whole.\n")
    choice = get_choice()
    return choice


def update_subject_record(subject_names, student_marks_in_subjects, total_marks_in_each_subject): # Function to update suject record

    while True:

        sub_name = input(f"Enter the name of subject to be updated: ")
        check = check_name_in_list(sub_name, subject_names)

        if check == True:
            for x in range(len(subject_names)):
                if sub_name == subject_names[x]:

                    while True:

                        choice = what_to_update()

                        if choice == 1: # Only updating subject name

                            while True: # Loop to check name doesn't exist in the list before
                                
                                sub_new_name = input(f"Enter the updated name for the subject here:")

                                check = check_name_in_list(sub_new_name, subject_names)

                                if check == True:
                                    print(f"This subject is already entered.\nPlease enter a new subject.")
                                    continue
                                
                                else:
                                    subject_names[x] = sub_new_name
                                    print(f"\'{sub_name}\' updated to \'{subject_names[x]}\' successfully.\n")
                                    return subject_names, student_marks_in_subjects, total_marks_in_each_subject

                        elif choice == 2: # Only updating student marks

                            while True: # Loop to check 0 <= student marks are <= out of marks

                                temp = student_marks_in_subjects[x]
                                st_new_marks = float(input(f"Enter the updated marks for subject(\'{subject_names[x]}\')"))

                                check = check_marks_range(st_new_marks, total_marks_in_each_subject[x])

                                if check == True:
                                    print(f"Invalid range for obtained marks.\nMarks should be in range (0 - {total_marks_in_each_subject[x]})")
                                    continue
                                
                                else:
                                    student_marks_in_subjects[x] = st_new_marks
                                    print(f"\'{temp}\' updated to \'{student_marks_in_subjects[x]}\' successfully.\n")

                                    return subject_names, student_marks_in_subjects, total_marks_in_each_subject
                        
                        elif choice == 3: # Only updating out of marks

                            while True: # Loop to check out of marks are >= student marks

                                temp = total_marks_in_each_subject[x]
                                tot_new_marks = float(input(f"Enter the updated total marks for subject(\'{subject_names[x]}\')"))

                                if tot_new_marks < student_marks_in_subjects[x]:
                                    print(f"Invalid range for total marks.\nTotal marks should be >= {student_marks_in_subjects[x]}")
                                    continue

                                else:
                                    total_marks_in_each_subject[x] = tot_new_marks
                                    print(f"\'{temp}\' updated to \'{total_marks_in_each_subject[x]}\' successfully.\n")

                                    return subject_names, student_marks_in_subjects, total_marks_in_each_subject

                        elif choice == 4: # Updating subject name, student marks, out of marks.
                            temp_name = sub_name
                            temp_st_marks = student_marks_in_subjects[x]
                            temp_tot_marks = total_marks_in_each_subject[x]

                            while True: # Loop to check 0 <= student marks <= out of marks and subject name doesn't exist in the list

                                # Checking name existance
                                sub_new_name = input(f"Enter the updated name for the subject here:")

                                check = check_name_in_list(sub_new_name, subject_names)

                                if check == True:
                                    print(f"This subject is already entered.\nPlease enter a new subject.")
                                    continue
                                
                                else:
                                    subject_names[x] = sub_new_name
                                
                                # Storing student marks in the list
                                st_new_marks = float(input(f"Enter the updated marks for subject(\'{sub_new_name}\')"))

                                # check = check_marks_range(st_new_marks, total_marks_in_each_subject[x])

                                # if check == True:
                                #     print(f"Invalid range for obtained marks.\nMarks should be in range (0 - {total_marks_in_each_subject[x]})")
                                #     continue
                                
                                # else:
                                student_marks_in_subjects[x] = st_new_marks

                                # Checking Out of marks range
                                while True:

                                    tot_new_marks = float(input(f"Enter the updated total marks for subject(\'{sub_new_name}\')"))

                                    if tot_new_marks < student_marks_in_subjects[x]:
                                        print(f"Invalid range for total marks.\nTotal marks should be >= {student_marks_in_subjects[x]}")
                                        continue
                                    
                                    else:
                                        total_marks_in_each_subject[x] = tot_new_marks
                                        break
                                break

                            print(f"\'{temp_name}\' updated to \'{subject_names[x]}\'")
                            print(f"\'{temp_st_marks}\' updated to \'{student_marks_in_subjects[x]}\'")
                            print(f"\'{temp_tot_marks}\' updated to \'{total_marks_in_each_subject[x]}\'")

                            return subject_names, student_marks_in_subjects, total_marks_in_each_subject
                        
                        else:
                            print(f"{choice} is not acepted. Please select value from (1 to 4).\n")
                            continue
                            
                    
        
        else:
            print(f"This subject is not found in the record.\nMake sure you enter a subject that is already entered.\n")
            continue









# Main program body to control interaction between the user.

while True:

    disply_menu()
    choice = get_choice()

    if choice == 1:
        student_name, father_name, subject_names, student_marks_in_subjects, total_marks_in_each_subject, system_break_check = enter_data(student_name, father_name, subject_names, student_marks_in_subjects, total_marks_in_each_subject)
    
    elif choice == 2:

        check = system_break_testing(system_break_check)

        if check == True:
            print(f"Sorry! there is no data to work on.\nMake sure to enter some data before calculating grade.\n")
            continue
        
        else:
            student_obtained_marks, total_subject_marks, average, percentage, grade = calculate_grade(student_marks_in_subjects, total_marks_in_each_subject)
        
    
    elif choice == 3:

        check = system_break_testing(system_break_check)

        if check == True:
            print(f"Sorry! there is no data to print.\nMake sure to enter some data before printing report card.\n")
            continue
        
        else:
            print_report_card(student_name, father_name, subject_names, student_marks_in_subjects, total_marks_in_each_subject, student_obtained_marks, total_subject_marks ,average, percentage, grade)

    elif choice == 4:

        if student_name == "null":
            print("Student name doesn't exists!\nYou might have deleted student record.")
            continue
        
        else:
            student_name = update_student_name()
            print(f"Student name updated successfully.\n")

    elif choice == 5:

        if father_name == "null":
            print("Father name doesn't exists!\nYou might have deleted student record.")
            continue
        
        else:
            father_name = update_father_name()
            print(f"Father name updated successfully.\n")

    elif choice == 6:

        check = system_break_testing(system_break_check)

        if check == True:
            print(f"Sorry no subject record found!\nEither you didn't entered data or might have deleted.")
            continue

        else:
            print("Deleting subject record.\n")
            subject_names, student_marks_in_subjects, total_marks_in_each_subject = delete_subject_record(subject_names, student_marks_in_subjects, total_marks_in_each_subject)
        
    elif choice == 7:

        check = system_break_testing(system_break_check)

        if check == True:
            print(f"Sorry no subject record found!\nEither you didn't entered data or might have deleted.")
            continue
        
        else:
            print(f"Updating subject record.\n")
            subject_names, student_marks_in_subjects, total_marks_in_each_subject = update_subject_record(subject_names, student_marks_in_subjects, total_marks_in_each_subject)

    elif choice == 8:
        os.system('cls')

    elif choice == 9:
        print(f"Successful system termination.\n{datetime.datetime.now()}\n")
        break
    
    elif choice == 10:

        check = system_break_testing(system_break_check)

        if check == True:
            print(f"No record found. Store student data before deleting student record.\n")
            continue

        else:
            print(f"Deleting Student record.\n")
            student_name = "null"
            father_name = "null"
            subject_names.clear()
            student_marks_in_subjects.clear()
            total_marks_in_each_subject.clear()
            student_obtained_marks = 0.0
            total_subject_marks = 0.0
            average = 0.0
            percentage = 0.0
            grade = "null"
            system_break_check = True
    
    else:
        print(f"{choice} isn't accepted! Select value from (1 to 10).\nThank you\n")




