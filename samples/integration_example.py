"""
Integration Example: Using Sample Features with AI QA Gatekeeper API

This script demonstrates how to:
1. Load sample features from JSON
2. Generate test blueprints
3. Load and analyze sample PRs
4. Generate reports
"""

import json
import requests
from pathlib import Path
from typing import List, Dict, Any

# Configuration
API_BASE_URL = "http://127.0.0.1:8000/api"
SAMPLES_DIR = Path(__file__).parent

class SampleDataLoader:
    """Load sample data from JSON files"""

    @staticmethod
    def load_features() -> List[Dict[str, Any]]:
        """Load all sample features"""
        with open(SAMPLES_DIR / "sample_feature.json") as f:
            return json.load(f)

    @staticmethod
    def load_test_cases() -> List[Dict[str, Any]]:
        """Load all sample test cases"""
        with open(SAMPLES_DIR / "sample_test_cases.json") as f:
            return json.load(f)

    @staticmethod
    def load_dependencies() -> Dict[str, Any]:
        """Load dependencies configuration"""
        with open(SAMPLES_DIR / "dependencies_config.json") as f:
            return json.load(f)

class BlueprintGenerator:
    """Generate test blueprints from sample features"""

    def __init__(self, api_url: str = API_BASE_URL):
        self.api_url = api_url

    def generate_from_feature(self, feature: Dict[str, Any]) -> Dict[str, Any]:
        """Generate blueprint from single feature"""
        payload = {
            "title": feature["title"],
            "description": feature["description"],
            "acceptance_criteria": "\n".join(feature["acceptance_criteria"])
        }

        response = requests.post(
            f"{self.api_url}/generate-blueprint",
            json=payload
        )

        if response.status_code != 200:
            raise Exception(f"API Error: {response.text}")

        return response.json()

    def generate_all_blueprints(self) -> Dict[str, Any]:
        """Generate blueprints for all features"""
        features = SampleDataLoader.load_features()
        results = {}

        for feature in features:
            feature_id = feature["id"]
            print(f"⏳ Generating blueprint for {feature_id}...")

            try:
                blueprint = self.generate_from_feature(feature)
                results[feature_id] = {
                    "status": "success",
                    "feature": feature,
                    "blueprint": blueprint
                }
                print(f"✅ {feature_id}: Generated {len(blueprint.get('tests', []))} tests")
            except Exception as e:
                results[feature_id] = {
                    "status": "error",
                    "error": str(e)
                }
                print(f"❌ {feature_id}: {e}")

        return results

class PRAnalyzer:
    """Analyze PRs against blueprints"""

    def __init__(self, api_url: str = API_BASE_URL):
        self.api_url = api_url

    def analyze_pr(
        self,
        pr_title: str,
        pr_description: str,
        pr_diff: str,
        blueprint: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze single PR"""
        payload = {
            "pr_title": pr_title,
            "pr_description": pr_description,
            "diff": pr_diff,
            "blueprint": blueprint
        }

        response = requests.post(
            f"{self.api_url}/analyze-pr",
            json=payload
        )

        if response.status_code != 200:
            raise Exception(f"API Error: {response.text}")

        return response.json()

class ReportGenerator:
    """Generate demo reports"""

    @staticmethod
    def feature_coverage_report(blueprints: Dict[str, Any]) -> str:
        """Generate coverage report for all features"""
        report = "# 📊 Feature Coverage Report\n\n"

        total_tests = 0
        successful = 0

        for feature_id, result in blueprints.items():
            if result["status"] == "success":
                feature = result["feature"]
                blueprint = result["blueprint"]
                tests = blueprint.get("tests", [])

                report += f"## {feature['title']}\n"
                report += f"- **Feature ID:** {feature_id}\n"
                report += f"- **Tests Generated:** {len(tests)}\n"
                report += f"- **Priority:** {feature.get('priority', 'N/A')}\n"
                report += f"- **Dependencies:** {', '.join(feature.get('dependencies', []))}\n\n"

                report += "### Tests:\n"
                for test in tests[:3]:  # Show first 3
                    report += f"- {test.get('title', 'Untitled')}\n"
                if len(tests) > 3:
                    report += f"- ... and {len(tests) - 3} more\n"

                report += "\n"
                total_tests += len(tests)
                successful += 1

        summary = f"\n## Summary\n"
        summary += f"- **Total Features:** {len(blueprints)}\n"
        summary += f"- **Successful:** {successful}\n"
        summary += f"- **Total Tests:** {total_tests}\n"

        return report + summary

def demo_scenario_1():
    """Demo Scenario 1: Single Feature (Password Reset)"""
    print("\n" + "="*70)
    print("🎯 DEMO SCENARIO 1: Single Feature Analysis")
    print("="*70)

    features = SampleDataLoader.load_features()
    feature = features[0]  # Password Reset feature

    print(f"\n📋 Feature: {feature['title']}")
    print(f"📝 Description: {feature['description']}")

    generator = BlueprintGenerator()
    blueprint = generator.generate_from_feature(feature)

    print(f"\n✅ Blueprint Generated!")
    print(f"   - Blueprint ID: {blueprint.get('blueprint_id')}")
    print(f"   - Tests Count: {len(blueprint.get('tests', []))}")
    print(f"\n📊 Test Cases Generated:")
    for test in blueprint.get('tests', []):
        print(f"   - {test.get('title')}")

def demo_scenario_2():
    """Demo Scenario 2: Multiple Features"""
    print("\n" + "="*70)
    print("🎯 DEMO SCENARIO 2: Multiple Features Analysis")
    print("="*70)

    generator = BlueprintGenerator()
    blueprints = generator.generate_all_blueprints()

    report = ReportGenerator.feature_coverage_report(blueprints)
    print("\n" + report)

def demo_scenario_3():
    """Demo Scenario 3: PR Analysis"""
    print("\n" + "="*70)
    print("🎯 DEMO SCENARIO 3: PR Analysis Against Blueprint")
    print("="*70)

    # Generate blueprint first
    features = SampleDataLoader.load_features()
    feature = features[0]

    generator = BlueprintGenerator()
    blueprint = generator.generate_from_feature(feature)

    print(f"\n📋 Blueprint: {feature['title']}")

    # Simulate PR analysis
    pr_title = "feat: implement password reset with OTP"
    pr_description = "Adds OTP-based password reset functionality"
    pr_diff = """
    diff --git a/auth/password_reset.py b/auth/password_reset.py
    new file mode 100644
    @@ -0,0 +1,50 @@
    +def generate_otp():
    +    return ''.join(random.choices(string.digits, k=6))
    +
    +def request_password_reset(email):
    +    user = User.query.filter_by(email=email).first()
    +    otp = generate_otp()
    +    cache.set(f"otp_{user.id}", otp, ttl=600)
    """

    analyzer = PRAnalyzer()
    analysis = analyzer.analyze_pr(pr_title, pr_description, pr_diff, blueprint)

    print(f"\n🔍 PR Analysis Results:")
    print(f"   - Risk Score: {analysis.get('risk_score', 'N/A')}/100")
    print(f"   - Missing Unit Tests: {len(analysis.get('missing_ut_tests', []))}")
    print(f"   - Missing Integration Tests: {len(analysis.get('missing_it_tests', []))}")

def main():
    """Main demo execution"""
    print("🚀 AI QA Gatekeeper - Sample Features Integration Demo")
    print("="*70)

    try:
        # Verify API is running
        response = requests.get(f"{API_BASE_URL.replace('api', 'docs')}")
        if response.status_code != 200:
            raise Exception("API not responding. Make sure uvicorn is running on port 8000")

        print("✅ API Connection Verified\n")

        # Run demo scenarios
        demo_scenario_1()
        demo_scenario_2()
        demo_scenario_3()

        print("\n" + "="*70)
        print("✨ Demo Complete!")
        print("="*70)

    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n⚠️  Make sure:")
        print("   1. Uvicorn server is running: uvicorn app.main:app --port 8000")
        print("   2. Sample files exist in samples/ directory")
        print("   3. Python dependencies are installed: pip install requests")

if __name__ == "__main__":
    main()

