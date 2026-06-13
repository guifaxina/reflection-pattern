def execute_code(code: str, df):
    exec_globals = {"df": df}

    exec(code, exec_globals)
