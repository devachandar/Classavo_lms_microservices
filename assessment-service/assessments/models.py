from django.db import models


class Quiz(models.Model):

    title = models.CharField(
        max_length=255
    )

    course_id = models.IntegerField()

    created_by = models.CharField(
        max_length=255
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.title
    
class Question(models.Model):

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="questions"
    )

    question_text = models.TextField()

    option_a = models.CharField(
        max_length=255
    )

    option_b = models.CharField(
        max_length=255
    )

    option_c = models.CharField(
        max_length=255
    )

    option_d = models.CharField(
        max_length=255
    )

    correct_answer = models.CharField(
        max_length=1
    )
    
class Submission(models.Model):

    quiz_id = models.IntegerField()

    student_id = models.CharField(
        max_length=255
    )

    score = models.IntegerField()

    submitted_at = models.DateTimeField(
        auto_now_add=True
    )

class SubmissionAnswer(models.Model):

    submission = models.ForeignKey(
        Submission,
        on_delete=models.CASCADE,
        related_name="answers"
    )

    question_id = models.IntegerField()

    selected_answer = models.CharField(
        max_length=1
    )

    is_correct = models.BooleanField()