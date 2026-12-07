#############################
#STORAGE
#############################

# import re
# import json
#
# from typing import Any
# from pathlib import Path
# from copy import deepcopy
# from abc import ABC, abstractmethod
#
# class StorageError(Exception):
#     """Базовая ошибка хранилища"""
#
# class LoadKeyError(StorageError):
#     """Ошибка загрузки по ключу"""
#
# class DeleteKeyError(StorageError):
#     """Ошибка при удалении ключа"""
#
# class KeyNotFoundError(StorageError):
#     """Ключ отсутствует в хранилище"""
#
# class Storage(ABC):
#     @abstractmethod
#     def save(self, key, data):
#         """Сохраняет данные; существующее значение перезаписывается."""
#
#     @abstractmethod
#     def load(self, key):
#         """Возвращает данные; Raises KeyNotFoundError, если ключа нет."""
#
#     @abstractmethod
#     def delete(self, key):
#         """Удаление данных; удаление существующих данных, вызовет Raises KeyError нельзя удалить несуществующий ключ."""
#
# _KEY_RE = re.compile(r"[\w-]+")
# print(_KEY_RE)
#
# def _validate_key(key: str):
#     if not _KEY_RE.fullmatch(key):
#         raise ValueError(f"Invalid key: {key!r}")
#
# class InMemoryStorage(Storage):
#     def __init__(self) -> None:
#         self._data: dict[str, Any] = {}
#
#     def save(self, key: str, data: Any) -> None:
#         _validate_key(key)
#         self._data[key] = deepcopy(data)
#
#     def load(self, key: str) -> Any:
#         _validate_key(key)
#         try:
#             return deepcopy(self._data[key])
#         except KeyError:
#             raise KeyNotFoundError(key) from None
#
#     def delete(self, key: str) -> Any:
#         _validate_key(key)
#         try:
#             del self._data[key]
#         except KeyError:
#             raise DeleteKeyError(key) from None
#
# class FileStorage(Storage):
#     def __init__(self, root: Path | str) -> None:
#         self._root = Path(root)
#         self._root.mkdir(parents=True, exist_ok=True)
#
#     def _path(self, key: str) -> Any:
#         _validate_key(key)
#         return self._root / f"{key}.json"
#
#     def save(self, key: str, data: Any) -> Any:
#         path = self._path(key)
#         payload = json.dumps(data, ensure_ascii=False)
#         tmp = path.with_suffix('.tmp')
#         tmp.write_text(payload, encoding="utf-8")
#         tmp.replace(path)
#
#     def load(self, key: str) -> Any:
#         try:
#             return json.loads(self._path(key).read_text(encoding="utf-8"))
#         except FileNotFoundError:
#             raise KeyNotFoundError(key) from None
#
#     def delete(self, key: str) -> Any:
#         try:
#             self._path(key).unlink()
#         except FileNotFoundError:
#             raise DeleteKeyError(key) from None
#
# class UserService:
#     """Клиент знает только интерфейс Storage"""
#
#     def __init__(self, storage: Storage) -> None:
#         self._storage = storage
#
#     def register(self, user_id: str, profile: dict[str, Any]) -> None:
#         self._storage.save(user_id, profile)
#
#     def get_profile(self, user_id: str) -> dict[str, Any]:
#         return self._storage.load(user_id)
#
#     def delete_profile(self, user_id: str) -> str:
#         self._storage.delete(user_id)
#         return f"Profile with id: {user_id} successfully deleted."
#
# import pytest
#
# @pytest.fixture(params=['memory', 'file'])
# def storage(request, tmp_path) -> Storage:
#     return InMemoryStorage() if request.param == 'memory' else FileStorage(tmp_path)
#
# def test_roundtrip(storage):
#     storage.save('k', {'a': [1, 2]})
#     assert storage.load('k') == {'a': [1, 2]}
#
# def test_load_returns_independent_copy(storage):
#     storage.save('k', [1])
#     storage.load('k').append(2)
#     assert storage.load('k') == [1]
#
# def test_missing_key(storage):
#     with pytest.raises(KeyNotFoundError):
#         storage.load('none')
#     with pytest.raises(KeyNotFoundError):
#         storage.delete('none')
#
# def test_evil_key(storage):
#     with pytest.raises(ValueError):
#         storage.save('../evil', 1)
#
# def test_cannot_instantiate_abstract(storage):
#     with pytest.raises(TypeError):
#         Storage()