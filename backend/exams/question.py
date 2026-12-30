class Question(models.Model):
    exam=models.ForeignKey(Exam,on_delete=models.CASCADE
    related-name='questions')
    text =models.TextField()
    options_a=models.CharField(max_length=255)
    options_b=models.CharField(max_length=255)
    options_c=models.CharField(max_length=255)
    options_d=models.CharField(max_length=255)
    correct_option=models.CharField(max_length=1,choices=[('A','Option A'),('B','Option B'),('C','Option C'),('D','Option D')])
    marks=models.PositiveIntegerField()

    def __str__(self):
          return self.question_text