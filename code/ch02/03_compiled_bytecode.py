import dis

src = "total = 15 + 20"
code_obj = compile(src, "<demo>", "exec")

print("Source :", src)
print("Bytecode bytes:", list(code_obj.co_code)[:8], "...")
print("\nPVM instructions (dis.dis):")
dis.dis(code_obj)
