from user import User
from collections import deque

class SocialNetwork:
    """Represents a social network of users"""
    def __init__(self, name):
        self._name = name
        self._users = {}

    def create_user(self, user_id: str, name: str) -> User:
        """Create and add a new user to the social network
        
        Args:
            user_id: The unique identifier of the user
            name: the name of the user
        
        Returns:
            User: the newly created User

        Raises:
            ValueError: If a user with the give ID already exists.
        """
        if user_id in self._users:
            raise ValueError(f"{id} already in the social network")

        user = User(user_id, name)
        self._users[user_id] = user

        return User

    def get_user(self, user_id: str) -> User:
        """Return the user with the given ID.

        Args:
            user_id: unique identifier of the user

        Returns:
            The user with the given ID

        Raises:
            ValueError: if no user with the given ID exists
        
        """
        if user_id not in self._users:
            raise ValueError(f"{user_id} not in Social Network")

        return self._users[user_id]

    def add_relationship(self, user_one_ID: str, user_two_ID: str):
        """Create a connection for two users

        args:
            user_one_ID: unique identifier of the user
            user_two_ID: unique identifier of the user
        
        Returns:
            True: on success
            False: on failure
        
        Raises:
            ValueError: if at least one user dosent exist.
        
        """

        if user_one_ID not in self._users or user_two_ID not in self._users:
            raise ValueError("At least one user is not in the social network")

        user_one = self.get_user(user_one_ID)
        user_two = self.get_user(user_two_ID)

        connection_one = user_one.add_connection(user_two_ID)
        connection_two = user_two.add_connection(user_one_ID)

        return connection_one and connection_two

    def connexion_degree(self, source_id, target_id):

        if source_id not in self._users or target_id not in self._users:
            return -1

        visited = {}

        def get_degree(user_id, degree):
            if degree == 3:
                return -1

            user = self.get_user(user_id)

            for connection_id in user.get_connections():
                if connection_id == target_id:
                    return degree + 1

                if connection_id not in visited:
                    visited.add(connection_id)

                    result = get_degree(connection_id, degree + 1)

                    if result != -1:
                        return result

            return -1
        return get_degree(source_id, 0)

    def get_close_network(self, user_id):
        if user_id not in self._users():
            return set()

        close_network = set()

        for target_id in self._users:
            degree = self.connexion_degree(user_id, target_id)

            if degree in (1,2,3):
                close_network.add(target_id)

        return close_network
            
    def closeness(self, user_id):

        if user_id not in self._users:
            raise ValueError(f"{user_id} not in social network")

        visited = {user_id}
        queue = deque([user_id, 0])
        total_distance = 0 

        while queue:
            current_id, distance = queue.popleft()
            current_user = self.get_user(current_id)

            for connection_id in current_user.get_connection():
                if connection_id not in visited:
                    visited.add(connection_id)

                    new_distance = distance + 1
                    total_distance += new_distance

                    queue.append((connection_id, new_distance))

        number_of_users = len(self._users)

        return (number_of_users - 1) / total_distance

