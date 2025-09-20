def disp(a,b):
    try:
        print("Task Started")
        print(a/b)
    except:
        print("some error is handelled")
    else:
        print("Task Executed withiut any exception.")
    finally:
        print("task ended")

disp(10,0)
disp(20,10)