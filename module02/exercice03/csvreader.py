class CsvReader:

    def __init__(self, filename=None, sep=' ', header=False, skip_top=0, skip_bottom=0):
        pass

    def __enter__(self):
        pass

    def __exit__(self, exc_type, exc, tb):
        pass

    def get_data(self):
        """
        """

    def get_header(self):
        """
        """

if __name__ == "__main__":
    with CsvReader('good.csv') as file:
        data = file.get_data()
        header = file.get_header()