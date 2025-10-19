def total_salary(path):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            total = 0
            count = 0
            
            for line in file:
                line = line.strip()
                if line:
                    name, salary = line.split(',')
                    total += int(salary)
                    count += 1
            
            if count == 0:
                return 0, 0
            
            average = round(total / count)
            return total, average
            
    except FileNotFoundError:
        print(f"Error: File {path} not found")
        return 0, 0
    except ValueError as e:
        print(f"Error: {e}")
        return 0, 0

total, average = total_salary('tasks_1/salary.txt')
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")