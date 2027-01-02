""" 
HackerRank Link: https://www.hackerrank.com/challenges/nested-list/problem?isFullScreen=true

Q.
Given the names and grades for each student in a class of  students, 
store them in a nested list and print the name(s) of any student(s) having 
the second lowest grade.

Note: If there are multiple students with the second lowest grade, 
order their names alphabetically and print each name on a new line.

"""



#take input from user
n=int(input())

student_record = []
for data in range(n):
    name = input()
    grade = float(input())
    student_record.append([name, grade])
    
    
#find the second lowest grade 
grade_list = []
for student in student_record:
    grade_list.append(student[1])
    
sorted_list = sorted(set(grade_list))
second_largest = sorted_list[1]


#print the name 
name_list = []
for student in student_record:
     if student[1] == second_largest:
        name_list.append(student[0])
    

name_list.sort()
for name in name_list:
    print(name)
    
    
# print(student_record)
# print(grade_list)
# print(sorted_list)
# print(second_largest)
# print(name_list)


