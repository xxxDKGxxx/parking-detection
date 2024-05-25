export async function readData(path) {
    try {
        const response = await fetch(path);
        console.log(response)
        if (!response.ok) {
            throw new Error('Brak dostepu do pliku.');
        }

        const jsonData = await response.json();
        const data = Object.values(jsonData);
        return data;
    } catch (error) {
        console.error('Wykryto blad. Nie odczytano danych z pliku.', error);
        return [];
    }
} // funkcja odczytujaca dane z pliku formatu JSON

