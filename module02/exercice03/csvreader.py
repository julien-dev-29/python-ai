class CsvReader:

    def __init__(self, filename=None, sep=',', header=False, skip_top=0, skip_bottom=0):
        self.filename = filename
        self.sep = sep
        self.header = header
        self.skip_top = skip_top
        self.skip_bottom = skip_bottom
        self.header_data = None
        self.data = []
        self.file = None

    def __enter__(self):
        try:
            self.file = open(self.filename, encoding="utf-8")
            lines = [line.strip().split(self.sep) for line in self.file.readlines()]

            if self.header:
                self.header_data = lines[0]
                self.skip_top += 1

            expect_len = len(lines[0])
            for line in lines:
                if len(line) != expect_len:
                    return None
                
            start = self.skip_top
            end = len(lines) - self.skip_bottom
            self.data = lines[start:end]

            return self

        except FileNotFoundError:
            return None
        
    def __exit__(self, exc_type, exc_value, traceback):
        if self.file:
            self.file.close()

    def get_data(self):
        """
        """
        return self.data

    def get_header(self):
        """
        """
        return self.header_data

if __name__ == "__main__":

    with CsvReader('good.csv', header=True, skip_top=1, skip_bottom=1) as file:
        if file is None:
            print("Fichier introuvable ou corrompu.")
        else:
            print("Header :", file.get_header())
            print("Data :", file.get_data())