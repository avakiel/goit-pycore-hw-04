def get_cats_info(path):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            cats_info = []
            for line in file:
                line = line.strip()
                if line:
                    id, name, age = line.split(',')
                    cats_info.append({
                        'id': id,
                        'name': name,
                        'age': age
                    })
            return cats_info
            
    except FileNotFoundError:
        print(f"Error: File {path} not found")
        return []
    except ValueError as e:
        print(f"Error: Invalid data format - {e}")
        return []
    except Exception as e:
        print(f"Unexpected error: {e}")
        return []

cats_info = get_cats_info("task_2/cats.txt")
print(cats_info)