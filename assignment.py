import random  
# The quiz data. Keys are states and values are their capitals.
capitals = {
    'Alabama': 'Montgomery', 'Alaska': 'Juneau', 'Arizona': 'Phoenix',
    'Arkansas': 'Little Rock', 'California': 'Sacramento', 'Colorado': 'Denver',
    'Connecticut': 'Hartford', 'Delaware': 'Dover', 'Florida': 'Tallahassee',
    'Georgia': 'Atlanta', 'Hawaii': 'Honolulu', 'Idaho': 'Boise',
    'Illinois': 'Springfield', 'Indiana': 'Indianapolis', 'Iowa': 'Des Moines',
    'Kansas': 'Topeka', 'Kentucky': 'Frankfort', 'Louisiana': 'Baton Rouge',
    'Maine': 'Augusta', 'Maryland': 'Annapolis', 'Massachusetts': 'Boston',
    'Michigan': 'Lansing', 'Minnesota': 'Saint Paul', 'Mississippi': 'Jackson',
    'Missouri': 'Jefferson City', 'Montana': 'Helena', 'Nebraska': 'Lincoln',
    'Nevada': 'Carson City', 'New Hampshire': 'Concord', 'New Jersey': 'Trenton',
    'New Mexico': 'Santa Fe', 'New York': 'Albany', 'North Carolina': 'Raleigh',
    'North Dakota': 'Bismarck', 'Ohio': 'Columbus', 'Oklahoma': 'Oklahoma City',
    'Oregon': 'Salem', 'Pennsylvania': 'Harrisburg', 'Rhode Island': 'Providence',
    'South Carolina': 'Columbia', 'South Dakota': 'Pierre', 'Tennessee': 'Nashville',
    'Texas': 'Austin', 'Utah': 'Salt Lake City', 'Vermont': 'Montpelier',
    'Virginia': 'Richmond', 'Washington': 'Olympia', 'West Virginia': 'Charleston',
    'Wisconsin': 'Madison', 'Wyoming': 'Cheyenne'
}

def generate_questions():


    questions = []
    states = list(capitals.keys())
    random.shuffle(states)
    

    for questionNum, state in enumerate(states):
        correctAnswer = capitals[state]
        wrongAnswers = list(capitals.values())
        wrongAnswers.remove(correctAnswer)
        wrongAnswers = random.sample(wrongAnswers, 3)
        answers = wrongAnswers + [correctAnswer]
        random.shuffle(answers)

        question = {
            'question': f'What is the capital of {state}?',
            'answers': answers,
            'correct': answers.index(correctAnswer)
        }
        questions.append(question)
    return questions

questions = generate_questions()


def fmat(questions):
    empty_list = []
    for i, a in enumerate(questions):
        # f.write(f'{i+1}. {a["question"]}\n')
        empty_list.append(f'{i+1}. {a["question"]}\n')
        for j, answer in enumerate(a['answers']):
            empty_list.append(f'   {"ABCD"[j]}. {answer}\n')
    return empty_list
        
def generating_text_files():
    for i in range(10):
        questions = generate_questions()
        fun = fmat(questions)
        quiz_File = open(f'new{i + 1}.txt', 'w')
        quiz_File.writelines(fun)
        quiz_File.close()
    
hey = generating_text_files()