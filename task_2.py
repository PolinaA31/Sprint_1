class Tester:

    def __init__(self, name): # добавила self
        self.name = name # добавила self, чтобы бралось значение конкретного объекта
        self.deadline = True # добавила self, чтобы бралось значение конкретного объекта

    def work_hard(self, deadline=True):
        if deadline: # убрала self, чтобы бралось значение? передаваемое методу
            print(self.name, 'Что ж, ещё часок поработаю!')
        else:
            print(self.name, 'Можно отдыхать')

tester_1 = Tester(name='tester_1')
tester_1.work_hard(deadline=False)  # 'tester_1 Можно отдыхать'
tester_2 = Tester(name='tester_2')
tester_2.work_hard(deadline=True)   # 'tester_2 Что ж, ещё часок поработаю!' 
