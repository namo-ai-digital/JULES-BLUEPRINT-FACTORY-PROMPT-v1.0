import unittest
from evolutionary_framework.learning.recursive_learning import RecursiveKnowledgeIntegrator

class TestRecursiveKnowledgeIntegrator(unittest.TestCase):
    def setUp(self):
        self.integrator = RecursiveKnowledgeIntegrator()

    def test_ingest_data(self):
        data = "test_experience"
        result = self.integrator.ingest_data(data)

        self.assertIn('depth_score', result)
        self.assertIn('efficiency_index', result)
        self.assertGreater(self.integrator.learning_rate_multiplier, 2.718) # Should have grown

    def test_integration_depth_growth(self):
        initial_depth = self.integrator.integration_depth
        self.integrator.ingest_data("step1")
        self.integrator.ingest_data("step2")
        self.assertGreater(self.integrator.integration_depth, initial_depth)

    def test_knowledge_storage(self):
        self.integrator.ingest_data("data1")
        self.assertEqual(len(self.integrator.knowledge_store), 1)

if __name__ == '__main__':
    unittest.main()
