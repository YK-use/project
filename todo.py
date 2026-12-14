import json
import os

DATA_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

def add_task(desc):
    tasks = load_tasks()
    task_id = len(tasks) + 1
    tasks.append({"id": task_id, "desc": desc, "done": False})
    save_tasks(tasks)
    print(f"已添加: [{task_id}] {desc}")

def list_tasks():
    tasks = load_tasks()
    for t in tasks:
        status = "[✓]" if t["done"] else "[ ]"
        print(f"{status} {t['id']}: {t['desc']}")

def done_task(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            print(f"已完成: [{task_id}] {t['desc']}")
            return
    print(f"错误: 找不到任务 {task_id}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("用法: python todo.py [add|list|done] [参数]")
        sys.exit(1)
    
    cmd = sys.argv[1]
    if cmd == "add" and len(sys.argv) > 2:
        add_task(sys.argv[2])
    elif cmd == "list":
        list_tasks()
    elif cmd == "done" and len(sys.argv) > 2:
        done_task(int(sys.argv[2]))
    else:
        print("未知命令")
