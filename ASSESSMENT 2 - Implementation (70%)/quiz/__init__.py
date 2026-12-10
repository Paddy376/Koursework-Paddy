from .db_nav import *
from .quiz_code import *

__all__ = ['start_quiz','no_q','answer_handle','db_add_question','db_get','db_delete_question']
__version__ = '0.2.0'


import sqlite3
con = sqlite3.connect('./data/quiz.db')

#make db if not already there
with con:
        c = con.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS quiz (
                id INTEGER PRIMARY KEY,
                Question STRING ,
                Options STRING ,
                Answer INTEGER NOT NULL
            )
        ''')
        con.commit()
con.close()



