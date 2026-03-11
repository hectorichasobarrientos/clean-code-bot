# Define a constant for the threshold value
THRESHOLD = 10

def process_data(data: list[int]) -> list[int]:
    """
    Process the input data by doubling values greater than the threshold.

    Args:
    - data (list[int]): The input data to be processed.

    Returns:
    - list[int]: The processed data.
    """
    processed_data = []
    for value in data:
        if value > THRESHOLD:
            processed_data.append(value * 2)
        else:
            processed_data.append(value)
    return processed_data

def write_data_to_file(data: list[int], filename: str) -> None:
    """
    Write the data to a file.

    Args:
    - data (list[int]): The data to be written.
    - filename (str): The name of the file to write to.
    """
    with open(filename, 'w') as file:
        for value in data:
            file.write(str(value) + "\n")

def main() -> None:
    # Example usage
    data = [1, 2, 11, 3, 12]
    processed_data = process_data(data)
    write_data_to_file(processed_data, 'out.txt')
    print("Data written to out.txt")

if __name__ == "__main__":
    main()