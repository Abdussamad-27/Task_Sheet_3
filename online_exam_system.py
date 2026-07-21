class exam:
    def evaluate(self,questions,answers,correct_ans,wrong_ans):
        self.questions=questions
        self.answers=answers
        self.correct_ans=correct_ans
        self.wrong_ans=wrong_ans
        
        temp=[]

        for i in self.questions:
            print("Q:",i)
            ans=input("ans:").strip().capitalize()

            temp.append(ans)


        for i,j in zip(self.answers,temp):#know about zip()
            if i==j:
                self.correct_ans=self.correct_ans+1
            else:
                print(j," is wrong answer,correct answer is ",i)
                self.wrong_ans=self.wrong_ans+1

        print(f"Student has given {self.correct_ans} correct answers and {self.wrong_ans} wrong  answers ")
    def calc_marks(self,marks):
        self.marks=marks

        obtained_marks=self.correct_ans
        return obtained_marks

    def grades(self,obtained_marks):
        self.obtained_marks=obtained_marks
        if(self.obtained_marks==10):
            # print("grade a")
            return "a"
        elif(self.obtained_marks>=7):
            return "b"
        elif(self.obtained_marks>=4):
            return "c"

        else:
            return "f"
    def calc_percentage(self):
        percentage=(self.correct_ans/self.marks)*100
        if(percentage>=35):
            return percentage,"pass"
        else:
             return percentage,"fail"


        
        


# created an object for class exam
c=exam()
# used list to store system question and answers
questions = [
    "What is the national animal of India?",
    "Which is the smallest state in India?",
    "What is the national flower of India?",
    "Which is the longest river in India?",
    "What is the official currency of India?",
    "Which Indian festival is known as the festival of lights?",
    "What is the national tree of India?",
    'Who is the "Father of the Nation" in India?',
    "What is India's national sport?",
    "Which desert is the largest in India?"
]

answers = [
    "Tiger","Goa","Lotus","Ganga","Rupee","Diwali","Banyan","Gandhi","Hockey","Thar"]


correct_ans=0
wrong_ans=0

# created function to check answers are correct or not
c.evaluate(questions,answers,correct_ans,wrong_ans)



marks=10
# calculating marks scored by student
obtained_marks=c.calc_marks(marks)
# checking grade of student
grade=c.grades(obtained_marks)
#  calculating percentagee and checking pass fail status of student
percentage,status=c.calc_percentage()

print(f"student has scored : {obtained_marks} ")
print(f"student has got grade :  {grade}")
print(f"student has got percentage :  {percentage}")
print(f"student's pass-fail status  :  {status}")

    