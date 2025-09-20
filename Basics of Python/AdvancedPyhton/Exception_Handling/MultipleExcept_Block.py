def disp(a,b):
    try:
        print(a/b)
    except ZeroDivisionError:
        print("zerodivisionerror occured and handelled")

    except TypeError:
        print("typeError occured and handelled")

    except NameError:
        print("name erroe occured and handeled")

    except:
        print("some error occured and handelled")

disp(10,10)