from .handles import *

__all__ = ['question_handle','db_add_question','db_get','db_delete_question']
__version__ = '0.1.0'


import sqlite3
con = sqlite3.connect('./data/quiz.db')

#make db if not already there
with con:
        c = con.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS quiz (
                id INTEGER PRIMARY KEY,
                Question STRING NOT NULL,
                Options STRING NOT NULL,
                Answer STRING NOT NULL
            )
        ''')
        con.commit()
con.close()


