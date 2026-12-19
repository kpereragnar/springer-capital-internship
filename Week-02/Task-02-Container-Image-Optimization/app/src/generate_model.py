import onnx
from onnx import TensorProto, helper

# Define a simple neural-network computation:
# input features -> matrix multiplication -> softmax probabilities

input_tensor = helper.make_tensor_value_info(
    "features", TensorProto.FLOAT, [None, 4]
)

output_tensor = helper.make_tensor_value_info(
    "probabilities", TensorProto.FLOAT, [None, 3]
)

weights = helper.make_tensor(
    "weights",
    TensorProto.FLOAT,
    [4, 3],
    [
        0.5, -0.2, 0.1,
        0.3,  0.8, -0.5,
       -0.4,  0.2, 0.7,
        0.1, -0.6, 0.4
    ]
)

bias = helper.make_tensor(
    "bias",
    TensorProto.FLOAT,
    [3],
    [0.1, 0.2, 0.3]
)

nodes = [
    helper.make_node(
        "MatMul",
        ["features", "weights"],
        ["linear"]
    ),
    helper.make_node(
        "Add",
        ["linear", "bias"],
        ["logits"]
    ),
    helper.make_node(
        "Softmax",
        ["logits"],
        ["probabilities"],
        axis=1
    )
]

graph = helper.make_graph(
    nodes,
    "LightweightClassifier",
    [input_tensor],
    [output_tensor],
    initializer=[weights, bias]
)

model = helper.make_model(
    graph,
    producer_name="SpringerCapital",
    opset_imports=[helper.make_opsetid("", 17)]
)

# Ensure compatibility with ONNX Runtime
model.ir_version = 10

onnx.checker.check_model(model)

onnx.save(model, "artifacts/classifier.onnx")

print("ONNX model generated successfully.")
print("Input features: 4")
print("Output classes: 3")
print("Saved to: artifacts/classifier.onnx")
