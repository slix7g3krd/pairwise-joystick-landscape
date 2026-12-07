# pairwise-joystick-landscape

## 领域

应用开发

## 主题

横屏虚拟摇杆与多点触控

## 说明

布局按安全区、摇杆按回中、多点按触点。

## 目录

- `mobile/__init__.py`
- `mobile/joystick.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_joystick.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
