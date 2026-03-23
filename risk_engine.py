import json

class GovernanceRiskEngine:
    def __init__(self, threshold=0.7):
        self.threshold = threshold
        # Weights as defined in architecture.md
        self.weights = {
            "retrieval": 0.3,   # R: Confidence from Azure Search
            "citation": 0.3,    # C: Mapping claims to sources
            "policy": 0.3,      # P: Hard safety check
            "freshness": 0.1    # F: Document versioning
        }

    def calculate_trust_score(self, r_score, citation_count, total_claims, policy_violation):
        """Calculates T = w_r*R + w_c*C + w_p*P + w_f*F"""
        # P: Policy Score (Immediate 0 if violation occurs)
        p_score = 0.0 if policy_violation else 1.0
        
        # C: Citation Completeness
        c_score = citation_count / total_claims if total_claims > 0 else 0.0
        
        # R: Retrieval Quality (Normalized)
        r_normalized = min(r_score, 1.0)
        
        # F: Freshness (Defaulting to 1.0 for MVP)
        f_score = 1.0 

        trust_score = (self.weights["retrieval"] * r_normalized +
                       self.weights["citation"] * c_score +
                       self.weights["policy"] * p_score +
                       self.weights["freshness"] * f_score)
        
        return round(trust_score, 2)

    def get_decision(self, score):
        """Returns the governance action based on the score."""
        if score >= self.threshold:
            return "ALLOW"
        elif score >= 0.4:
            return "DEFER (Review Required)"
        else:
            return "BLOCK (Policy Violation)"
