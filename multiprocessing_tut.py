from concurrent.futures import ProcessPoolExecutor
import multiprocessing
import requests

def downloadFile(url, name):
    response = requests.get(url)
    with open(f"{name}.jpg", "wb") as f:
        f.write(response.content)

if __name__ == "__main__":
    url = "https://picsum.photos/200/300"
    # pros = []

    # for i in range(5):
    #     p = multiprocessing.Process(target=downloadFile, args=(url, i))
    #     p.start()
    #     pros.append(p)

    # for p in pros:
    #     p.join()
    with ProcessPoolExecutor() as executer:
        l1 = [url for i in range(60)]
        l2 = [i for i in range(60)]
        results = executer.map(downloadFile, l1 , l2)
        for r in results:
            print(r)