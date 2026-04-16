# report

## 基本信息

- 你的仓库地址：https://github.com/f-u-t-u-r-e/dev-05.git
- 开发分支名：task/fix-protocol
- Pull Request 链接（如果有）：无

## 我做了什么

请简单写一下：

- 我先看了 `TASK.md`、`protocol.py`、`server.py`、`tests/test_protocol.py`
- 我运行了 `pytest`、`python -c 'import protocol ...'`、`git status --short`
- 我补全了 `protocol.py` 里的 `ECHO`、`UPPER`、`ADD` 逻辑，并新增 `tests/conftest.py` 解决测试导入路径问题

## 我遇到的问题

请简单说明：

- 一开始 `pytest` 在收集阶段失败，报错 `ModuleNotFoundError: No module named 'protocol'`
- 之后根据测试内容可以看出，`ECHO`、`UPPER`、`ADD` 还没有实现，`ADD` 还需要处理参数非法的情况

## 我如何验证

例如：

- `pytest`
- `python server.py`
- `python client_example.py`

## 总结

请简单写一下：

- 我学到了要先看测试再补实现，很多需求其实已经直接写在测试里
- 这次最难的是先定位测试为什么没有开始执行，问题不在业务逻辑，而在测试导入路径
