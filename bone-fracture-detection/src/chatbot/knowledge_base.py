class KnowledgeBase:
    def __init__(self):
        self.fracture_info = {
            "tibia": {
                "description": "The tibia, or shinbone, is the larger and stronger of the two bones in the lower leg.",
                "symptoms": ["Pain", "Swelling", "Bruising", "Deformity"],
                "treatment": "Rest, ice, compression, elevation (RICE), and possibly surgery."
            },
            "radius": {
                "description": "The radius is one of the two large bones of the forearm, the other being the ulna.",
                "symptoms": ["Pain", "Swelling", "Inability to move the wrist or arm"],
                "treatment": "Immobilization with a cast or splint, and in some cases, surgery."
            },
            "humerus": {
                "description": "The humerus is the long bone in the upper arm that runs from the shoulder to the elbow.",
                "symptoms": ["Severe pain", "Swelling", "Inability to move the shoulder or arm"],
                "treatment": "Rest, ice, and immobilization, with possible surgical intervention."
            },
            "femur": {
                "description": "The femur is the thigh bone, the longest and strongest bone in the body.",
                "symptoms": ["Intense pain", "Swelling", "Inability to bear weight"],
                "treatment": "Surgery is often required, along with rehabilitation."
            }
        }

    def get_fracture_info(self, bone_name):
        return self.fracture_info.get(bone_name.lower(), "No information available for this bone.")