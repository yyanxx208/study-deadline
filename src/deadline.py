"""Study deadline tracker: add, list and check assignment deadlines."""
import argparse, json, os
from datetime import datetime

DB = os.path.expanduser("~/.study_deadlines.json")

def load():
    if os.path.exists(DB):
        with open(DB, encoding="utf-8") as f: return json.load(f)
    return []

def save(items):
    with open(DB, "w", encoding="utf-8") as f: json.dump(items, f, ensure_ascii=False, indent=2)

def add(course, title, due):
    datetime.strptime(due, "%Y-%m-%d %H:%M")
    items = load(); items.append({"course": course, "title": title, "due": due, "done": False})
    save(items); print(f"已添加：{course}《{title}》截止 {due}")

def show():
    items = sorted(load(), key=lambda x: x["due"])
    now = datetime.now()
    for i, x in enumerate(items):
        due = datetime.strptime(x["due"], "%Y-%m-%d %H:%M")
        left = due - now
        state = "已完成" if x["done"] else ("已逾期" if left.total_seconds() < 0 else f"还剩 {left.days} 天 {left.seconds//3600} 小时")
        print(f"{i}. [{state}] {x['course']}《{x['title']}》{x['due']}")

def done(index):
    items = load(); items[index]["done"] = True; save(items); print("已标记完成")

def main():
    p = argparse.ArgumentParser(description="作业截止提醒")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("course"); a.add_argument("title"); a.add_argument("due", help="格式 2026-12-20 16:35")
    sub.add_parser("list")
    d = sub.add_parser("done"); d.add_argument("index", type=int)
    args = p.parse_args()
    if args.cmd == "add": add(args.course, args.title, args.due)
    elif args.cmd == "list": show()
    else: done(args.index)

if __name__ == "__main__": main()
