# study-deadline

一个轻量的作业截止时间管理工具，帮学生不再错过作业 deadline。

## 功能
- 添加作业：课程、标题、截止时间
- 按截止时间排序列出，显示剩余天数/小时
- 标记完成、逾期提醒

## 使用
```bash
python src/deadline.py add 微积分 第四章作业 "2026-12-20 16:35"
python src/deadline.py list
python src/deadline.py done 0
```

## 测试
```bash
pytest
```

## License
MIT
