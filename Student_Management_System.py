Student = {}
while True:
    print('______Wellcome Student______ ')
    print("1.Add Student")
    print("2.View Student")
    print("3.student result")
    print("4.Exit")
    Student_response = input("write 1,2, or 3")
    if Student_response == "1":
        name = input("Enter Student Name: ")
        marks = int(input("Enter Student Marks: "))
        Student[name] = marks
        print('Student Added Successfully')
    elif Student_response == "2":
        if not Student:
            print('No Student Found')
        else:
            print('Student List:')
            for name, marks in Student.items():
                print(f'Name: {name}, Marks: {marks}')    
    elif Student_response == "3":
        name = input("Enter Student Name to view result: ")
        if name in Student:
            marks = Student[name]
            print(f'Student Name: {name}, Marks: {marks}')
            if marks >= 90:
                print('Grade: A+')
            elif marks >= 80:
                print('Grade: A')
            elif marks >= 70:
                print('Grade: B')
            elif marks >= 60:
                print('Grade: C')
            elif marks >= 50:
                print('Grade: D')
            elif marks >= 40:
                print('Grade: E')
            elif marks < 40:
                print('Grade: F')
        else:
            print('Student not found')
    elif Student_response == "4":
      print('Good By')
      break
    else:
        print('Invalid input')
