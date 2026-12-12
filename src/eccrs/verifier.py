"""Lightweight Naive Bayes emergency alert authenticity classifier."""

from typing import Iterable, List, Tuple

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

DEFAULT_TRAINING_DATA: List[Tuple[str, int]] = [
    ("Bomb blast in city center, need immediate help!", 1),
    ("Flood warning issued for entire region, evacuate now!", 1),
    ("Earthquake tremors reported, dispatch rescue teams to sector 4.", 1),
    ("Medical emergency at relief camp, urgent ambulance required.", 1),
    ("Aliens landed in the capital, total chaos!", 0),
    ("Zombies attacking citizens, urgent military action needed!", 0),
    ("Secret portal opened downtown, share before deleted!", 0),
    ("Free gold distributed at stadium tonight, forward to everyone!", 0),
]


class AlertVerifier:
    """Classifies citizen-submitted emergency alerts as REAL (1) or FAKE (0)."""

    def __init__(self) -> None:
        self.vectorizer = CountVectorizer()
        self.model = MultinomialNB()
        self._fitted = False

    def fit(self, samples: Iterable[Tuple[str, int]] = DEFAULT_TRAINING_DATA) -> "AlertVerifier":
        texts, labels = zip(*samples)
        features = self.vectorizer.fit_transform(texts)
        self.model.fit(features, labels)
        self._fitted = True
        return self

    def predict(self, alerts: List[str]) -> List[str]:
        if not self._fitted:
            self.fit()
        features = self.vectorizer.transform(alerts)
        preds = self.model.predict(features)
        return ["REAL" if int(p) == 1 else "FAKE" for p in preds]
