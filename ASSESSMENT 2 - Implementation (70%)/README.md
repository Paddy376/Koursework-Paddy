# The Quiz
by Paddy

# **Quiz Workflow:**
1. Start main function.
2. Type your answer (as a number) to the multiple choice question.
3. Try your best!

# **Administration:**

*Database operations:*

- db_get(n) 
 
    -> retrieves the **n**<sup>th</sup> entry.
- db_add_question(question, options, answer, id)
    
    -> Adds **question** (string), with **options** (string), **answer** (integer) and optional **id** (integer), if **id** is not suplied, DB will auto increment from the most significant entry.
- db_delete_question(n)

    -> Deletes the **n**<sup>th</sup> entry.