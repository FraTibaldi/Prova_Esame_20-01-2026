from database.DB_connect import DBConnect
from model.artist import Artist
from model.connection import Connection


class DAO:

    @staticmethod
    def get_all_artists():

        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT *
                FROM artist a
                """
        cursor.execute(query)
        for row in cursor:
            artist = Artist(id=row['id'], name=row['name'])
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_artists_with_min_albums(min_albums, dict_artisti):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT al.artist_id
                FROM album al
                GROUP BY al.artist_id
                HAVING COUNT(*) >= %s
                """
        cursor.execute(query, (min_albums, ))
        for row in cursor:
            artist = dict_artisti[row["artist_id"]]
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_edges(dict_artisti):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT al1.artist_id AS artist_id1, al2.artist_id AS artist_id2, COUNT(DISTINCT t1.genre_id) AS n_genres
                FROM album al1, track t1, album al2, track t2
                WHERE t1.album_id = al1.id 
                AND t2.album_id = al2.id 
                AND t1.genre_id = t2.genre_id
                AND al1.artist_id < al2.artist_id
                GROUP BY artist_id1, artist_id2
                """
        cursor.execute(query)
        for row in cursor:
            artist1 = dict_artisti[row["artist_id1"]]
            artist2 = dict_artisti[row["artist_id2"]]
            connection = Connection(artist1, artist2, weight = row["n_genres"])
            result.append(connection)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_artist_with_min_durations(dict_artisti, min_duration):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        duration_in_ms = min_duration * 60 * 1000
        query = """
                    SELECT DISTINCT al.artist_id
                    FROM album al, track tr
                    WHERE tr.album_id = al.id AND tr.milliseconds >= %s
                    """
        cursor.execute(query, (duration_in_ms, ))
        for row in cursor:
            artist = dict_artisti[row["artist_id"]]
            result.append(artist)
        cursor.close()
        conn.close()
        return result
