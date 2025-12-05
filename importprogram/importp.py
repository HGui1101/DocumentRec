import tkinter as tk
from tkinter import ttk
from tkinterdnd2 import DND_FILES, TkinterDnD
import os
def select_multiple_folders():
    file_list=[]
    def on_drop(event):
        """处理拖放事件"""
        nonlocal file_list  # 声明使用外层函数的file_list变量

        # 获取拖放的文件/文件夹路径列表
        dropped_items = root.tk.splitlist(event.data)

        # 过滤出文件夹路径（使用os.path.isdir更可靠）
        folder_paths = [path for path in dropped_items if os.path.isdir(path)]

        # 更新外层函数的file_list
        file_list = folder_paths.copy()
        # 清空列表框并添加新路径
        listbox.delete(0, tk.END)
        for path in folder_paths:
         listbox.insert(tk.END, path)
     # 显示结果
        result_label.config(text=f"已选择 {len(folder_paths)} 个文件夹")
        return file_list

    #def remove_selected():
        # """移除选中的文件夹"""
        # selected_indices = listbox.curselection()
        # if selected_indices:
        #     for index in reversed(selected_indices):
        #         del file_list[index]
        #     result_label.config(text=f"已选择 {len(file_list)} 个文件夹")

    def confirm_selection():
        """确认选择并关闭窗口"""
        root.quit()  # 退出主循环，但不销毁窗口



    # 创建主窗口
    root = TkinterDnD.Tk()
    root.title("拖放选择多个文件夹")
    root.geometry("600x400")

    # 创建按钮框架
    button_frame = tk.Frame(root)
    button_frame.pack(pady=10)

    # 创建提示标签
    label = ttk.Label(root, text="请将文件夹拖放到下方区域：", font=("Arial", 12))
    label.pack(pady=10)

    # 创建列表框显示选中的文件夹
    listbox = tk.Listbox(root, width=80, height=15)
    listbox.pack(padx=20, pady=10)

    # 创建结果标签
    result_label = ttk.Label(root, text="等待拖放...", font=("Arial", 10))
    result_label.pack(pady=5)

    # 绑定拖放事件
    listbox.drop_target_register(DND_FILES)
    listbox.dnd_bind('<<Drop>>', on_drop)

    #remove_btn = tk.Button(button_frame, text="移除选中", command=remove_selected)
    #remove_btn.pack(side=tk.LEFT, padx=5)

    confirm_btn = tk.Button(button_frame, text="确认选择", command=confirm_selection)
    confirm_btn.pack(side=tk.LEFT, padx=5)
    # 运行主循环
    root.mainloop()
    print(file_list)
    root.destroy()
    return file_list


import tkinter as tk
from tkinter import messagebox


def send_info(title="信息",prompt="请输入报告信息："):
    """
    极简弹窗：仅用于获取用户填写的报错信息
    :param prompt: 输入提示文字
    """
    # 创建弹窗窗口
    win = tk.Tk()
    win.title(title)
    win.geometry("400x200")  # 固定大小：宽400，高200

    label = tk.Label(win, text=prompt, font=("Arial", 12))
    label.pack(pady=10)

    def cancel():
        win.destroy()

    btn_frame = tk.Frame(win)
    btn_frame.pack(pady=40)
    tk.Button(btn_frame, text="取消", command=cancel,width=10).grid(row=0, column=1, padx=20)

    win.mainloop()



def add_multiple_folders(new_folders):
    # 读取所有行到列表
    current_dir = os.getcwd()
    print("当前工作目录:", current_dir)
    if new_folders:
        lines=[]
        try:
         with open(".list", "r", encoding="utf-8") as f:
            content = f.read().strip()  # 读取并去除首尾空白
            # 拆分后还原类型（数字转int，字符串保留）
            for item in content.split("\n"):
                lines.append(item)  # 保留字符串
            print(f"读取的目录")
            for line in lines:
              print(f"{line}\n")
        except FileNotFoundError:#自动生成文件在脚本存在的文件夹下（暂定）
            with open(".list", "x", encoding="utf-8") as f:
                pass

        for foler in new_folders:
            if foler not in lines:
                lines.append(foler)

        with open('.list', 'w', encoding='utf-8') as file:
           file.write("\n".join(map(str, lines)))

    with open('.list', 'r', encoding='utf-8') as file:
     lines = file.readlines()
     print(f"添加后的目录")
     for line in lines:
      print(f"{line}")
     send_info(prompt=f"添加后共有{len(lines)}个文件待处理")

def read_addedfolders(filename=".list"):
    try:
        lines=[]
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read().strip()  # 读取并去除首尾空白
            # 拆分后还原类型（数字转int，字符串保留）
            for item in content.split("\n"):
                lines.append(item)  # 保留字符串
        print(f"读取的目录")
        for line in lines:
            print(f"{line}\n")
    except FileNotFoundError:
        current_dir = os.getcwd()
        print("在", current_dir,"下未找到名为", filename,"的文件")

if __name__ == "__main__":
    # 调用函数选择文件夹
    folers = select_multiple_folders()
    add_multiple_folders(folers)

    # selected_folders = select_multiple_folders()
    # print(selected_folders)
    # # 处理返回的结果
    # if selected_folders:
    #     print("你选择的文件夹列表：")
    #     for folder in selected_folders:
    #         print(f"{folder}")
    #
    #     print(f"\n开始处理这些文件夹...")
    #     # 在这里添加你的文件夹处理逻辑
    # else:
    #     print("未选择任何文件夹或已取消操作")