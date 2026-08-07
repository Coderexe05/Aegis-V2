import time
import json
import numpy as np
from enum import Enum
from dataclasses import dataclass, asdict
from typing import Dict, List, Any

# ==========================================
# 1. ENUMS & DATA STRUCTURES
# ==========================================

class ActionDirective(Enum):
    ALLOW = "ALLOW_TRANSACTION"
    STEP_UP = "TRIGGER_TUI_BIOMETRIC"
    QUARANTINE = "SILENT_QUARANTINE"
    BLOCK = "HARD_BLOCK_AND_REPORT"

@dataclass
class ClientTelemetry:
    active_screen_share: bool
    ambient_device_variance: float  # Identifies foreign Wi-Fi/Bluetooth density
    gyro_tremor_variance: float     # Micro-tremors
    tap_pressure_deviation: float   # Force of touch
    edge_ai_threat_score: float     # Vishing/Smishing local NLP score
    is_trusted_ui_active: bool

@dataclass
class TransactionPayload:
    txn_id: str
    remitter_vpa: str
    payee_vpa: str
    amount: float
    telemetry: ClientTelemetry

# ==========================================
# 2. CLIENT-SIDE ENGINE (Simulated SDK)
# ==========================================

class AegisClientSDK:
    """Simulates the embedded mobile security SDK."""
    
    @staticmethod
    def calculate_duress_index(telemetry: ClientTelemetry) -> float:
        # Mathematical weights based on AEGIS formulation
        w1, w2, w3 = 0.35, 0.25, 0.40
        
        duress = (
            (w1 * telemetry.gyro_tremor_variance) +
            (w2 * telemetry.tap_pressure_deviation) +
            (w3 * telemetry.edge_ai_threat_score)
        )
        return min(max(duress, 0.0), 1.0)

    @staticmethod
    def evaluate_hardware_integrity(telemetry: ClientTelemetry) -> float:
        risk = 0.0
        if telemetry.active_screen_share:
            risk += 0.60
        if telemetry.ambient_device_variance > 0.8:
            risk += 0.30
        if not telemetry.is_trusted_ui_active:
            risk += 0.10
        return min(risk, 1.0)

# ==========================================
# 3. SERVER-SIDE ENGINE (Banking & DPIP)
# ==========================================

class MuleHunterGNN:
    """Simulates Graph Neural Network community detection."""
    def __init__(self):
        # Simulated multi-dimensional node embeddings
        self.node_embeddings = {
            "merchant_legit@hdfc": np.array([0.01, 0.05, 0.02]),
            "mule_node_alpha@ybl": np.array([0.88, 0.95, 0.76]),
            "scam_hub@icici": np.array([0.99, 0.98, 0.95])
        }

    def compute_subgraph_risk(self, vpa: str) -> float:
        embedding = self.node_embeddings.get(vpa, np.random.uniform(0.05, 0.15, 3))
        # Simulated message passing activation (Mean pooling)
        return float(np.mean(embedding))

class DPIPSmartRegistry:
    """Simulates the National Negative Registry lookup."""
    def __init__(self):
        self.flagged_hashes = ["mule_node_alpha@ybl", "scam_hub@icici"]

    def query_registry(self, vpa: str) -> float:
        return 0.95 if vpa in self.flagged_hashes else 0.05

# ==========================================
# 4. UNIFIED DECISION ENGINE
# ==========================================

class AegisCentralBrain:
    def __init__(self):
        self.gnn = MuleHunterGNN()
        self.dpip = DPIPSmartRegistry()

    def process_transaction(self, payload: TransactionPayload) -> str:
        start_time = time.perf_counter()

        # 1. Client-Side Evaluation
        duress = AegisClientSDK.calculate_duress_index(payload.telemetry)
        hardware_risk = AegisClientSDK.evaluate_hardware_integrity(payload.telemetry)
        client_risk = (duress * 0.5) + (hardware_risk * 0.5)

        # 2. Server-Side Evaluation
        gnn_risk = self.gnn.compute_subgraph_risk(payload.payee_vpa)
        dpip_risk = self.dpip.query_registry(payload.payee_vpa)
        velocity_risk = 0.85 if payload.amount > 50000 else 0.15

        # 3. Unified Risk Score (URS) Calculation
        urs = (0.35 * client_risk) + (0.30 * gnn_risk) + (0.25 * dpip_risk) + (0.10 * velocity_risk)
        
        # 4. Threat Matrix Routing
        action = ActionDirective.ALLOW
        if urs >= 0.80:
            action = ActionDirective.QUARANTINE if duress > 0.75 else ActionDirective.BLOCK
        elif 0.50 <= urs < 0.80:
            action = ActionDirective.STEP_UP

        latency_ms = (time.perf_counter() - start_time) * 1000

        # Output Generation
        report = {
            "Transaction_ID": payload.txn_id,
            "Target_VPA": payload.payee_vpa,
            "Metrics": {
                "Client_Duress_Score": round(duress, 3),
                "Hardware_Risk_Score": round(hardware_risk, 3),
                "GNN_Topology_Score": round(gnn_risk, 3),
                "DPIP_Network_Score": round(dpip_risk, 3)
            },
            "Unified_Risk_Score": round(urs, 3),
            "Final_Action": action.value,
            "Latency_ms": round(latency_ms, 2)
        }
        
        return json.dumps(report, indent=4)

# ==========================================
# 5. EXECUTION & SIMULATION
# ==========================================

if __name__ == "__main__":
    print("\n[+] Initializing AEGIS-v2 Unified Defense Engine...")
    engine = AegisCentralBrain()

    # Scenario 1: Legitimate Transaction
    legit_txn = TransactionPayload(
        txn_id="TXN_1001",
        remitter_vpa="alice@okbank",
        payee_vpa="merchant_legit@hdfc",
        amount=1500.0,
        telemetry=ClientTelemetry(False, 0.1, 0.05, 0.1, 0.0, True)
    )

    # Scenario 2: Active Coercion (Screen Sharing + Vishing + Micro-tremors)
    fraud_txn = TransactionPayload(
        txn_id="TXN_1002",
        remitter_vpa="bob@sbi",
        payee_vpa="scam_hub@icici",
        amount=85000.0,
        telemetry=ClientTelemetry(True, 0.9, 0.85, 0.9, 0.95, False)
    )

    print("\n[>] Processing Routine Payment (Coffee Shop)...")
    print(engine.process_transaction(legit_txn))

    print("\n[>] Processing High-Risk Payment (AnyDesk Vishing Attack)...")
    print(engine.process_transaction(fraud_txn))