def make_crazy_lib(filename):

    try:
        file = open(filename, "r")
        text = ''

        for line in file:
            text = text + process_line(line)

        file.close()
        return text

    except FileNotFoundError:
        print("File not found")
    except IsADirectoryError:
        print("Directory not found")
    except PermissionError:
        print("Permission denied")
    except:
        print("Unexpected error")


placeholders = ['NOUN', 'ADJECTIVE', 'VERB', 'VERB_ING']
answers = {}

def process_line(line):
    processed_line = ''
    words = line.split()

    for word in words:
        stripped = word.strip('.,;?!')

        if stripped in placeholders:
            if stripped not in answers:
                answers[stripped] = input('Enter a ' + stripped + ': ')

            processed_line += answers[stripped]

            if word[-1] in '.,;?!':
                processed_line += word[-1]

            processed_line += ' '

        else:
            processed_line += word + ' '

    return processed_line + '\n'


def save_crazy_lib(filename, text):
    try:
        file = open(filename, "w")
        file.write(text)
        file.close()
    except:
        print("File not found")


def main():
    filename = r"C:\Users\User\Downloads\testcode.txt"
    lib = make_crazy_lib(filename)

    if lib is not None:
        save_crazy_lib(
            r"C:\Users\User\Downloads\testcode.txt",
            lib
        )


if __name__ == "__main__":
    main()
