from flask import Flask, redirect, render_template
from utils import *

app = Flask(__name__)


@app.errorhandler(404)
def invalid_route(e):
    return redirect("/")


question_num = 0  # starts with 0


@app.route('/')
def homepage():
    num_of_questions = total_questions()
    return render_template("main_trivia_page.html",
                           num_of_questions=num_of_questions,
                           question_num=question_num,
                           )


@app.route('/question')
def questions_page():
    num_of_questions = total_questions()
    if question_num == total_questions():
        return redirect('/final')
    question = read_question(question_num)
    return render_template("question.html",
                           num_of_questions=num_of_questions,
                           question_num=question_num,
                           question=question)


@app.route('/answer/<int:number>')
def answer(number):
    global question_num
    if int(read_question(question_num).correct_answer) == number:  # if answer <number> is correct
        question_num += 1
        return redirect('/correct_answer')
    else:
        return redirect("/wrong_answer")


@app.route('/correct_answer')
def correct_answer():
    if question_num == total_questions():
        return redirect('/final')
    else:
        return render_template("correct_answer.html")


@app.route('/wrong_answer')
def wrong_answer():
    return render_template("wrong_answer.html")


@app.route('/final')
def final():
    return render_template("final.html")


@app.route('/restart')
def restart():
    global question_num
    question_num = 0
    shuffle_questions()
    return redirect('/')


if __name__ == "__main__":
    app.run(debug=True)
