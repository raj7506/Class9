#taking the input for the student attednding the exam or not
medical_cause = input("did you have medical cause Y or N: ")
#take an input for the attendence
attend = int(input("enter the attendence of the student: "))
if medical_cause=="Y":
    print("Allow")
else:
    if attend>=75:
        print("Allow")
    else:
        print("Not allowed")