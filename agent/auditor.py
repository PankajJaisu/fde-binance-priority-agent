"""
Security and risk auditor for trading strategy code.
"""

import re
import ast
from typing import Dict, List, Tuple
from dataclasses import dataclass


@dataclass
class AuditResult:
    """Result of a security audit."""
    
    security_score: float
    critical_issues: List[str]
    warnings: List[str]
    recommendations: List[str]
    passed: bool


class StrategyAuditor:
    """Audits trading strategy code for security and risk management."""
    
    def __init__(self):
        self.critical_checks = [
            self._check_api_key_exposure,
            self._check_stop_loss,
            self._check_error_handling,
        ]
        self.warning_checks = [
            self._check_position_sizing,
            self._check_rate_limiting,
            self._check_input_validation,
        ]
        self.recommendation_checks = [
            self._check_logging_security,
            self._check_type_hints,
            self._check_async_pattern,
        ]
    
    def audit(self, code: str) -> AuditResult:
        """
        Perform a comprehensive security audit on trading strategy code.
        
        Args:
            code: Python code to audit
            
        Returns:
            AuditResult with score and findings
        """
        critical_issues = []
        warnings = []
        recommendations = []
        
        for check in self.critical_checks:
            result, message = check(code)
            if not result:
                critical_issues.append(message)
        
        for check in self.warning_checks:
            result, message = check(code)
            if not result:
                warnings.append(message)
        
        for check in self.recommendation_checks:
            result, message = check(code)
            if not result:
                recommendations.append(message)
        
        security_score = self._calculate_score(
            critical_issues, warnings, recommendations
        )
        
        passed = len(critical_issues) == 0 and security_score >= 95.0
        
        return AuditResult(
            security_score=security_score,
            critical_issues=critical_issues,
            warnings=warnings,
            recommendations=recommendations,
            passed=passed,
        )
    
    def _calculate_score(
        self, critical: List[str], warnings: List[str], recommendations: List[str]
    ) -> float:
        """Calculate security score based on findings."""
        score = 100.0
        score -= len(critical) * 30.0
        score -= len(warnings) * 10.0
        score -= len(recommendations) * 2.0
        return max(0.0, score)
    
    def _check_api_key_exposure(self, code: str) -> Tuple[bool, str]:
        """Check if API keys are hardcoded or logged."""
        patterns = [
            r'api_key\s*=\s*["\'][\w-]{20,}["\']',
            r'secret\s*=\s*["\'][\w-]{20,}["\']',
            r'API_KEY\s*=\s*["\'][\w-]{20,}["\']',
            r'print.*api_key',
            r'print.*secret',
            r'log.*api_key',
            r'log.*secret',
        ]
        
        for pattern in patterns:
            if re.search(pattern, code, re.IGNORECASE):
                return False, "CRITICAL: API key exposure detected (hardcoded or logged)"
        
        if 'os.getenv' not in code and 'os.environ' not in code:
            if 'api_key' in code.lower() or 'secret' in code.lower():
                return False, "CRITICAL: API keys not loaded from environment variables"
        
        return True, ""
    
    def _check_stop_loss(self, code: str) -> Tuple[bool, str]:
        """Check if stop-loss mechanism is implemented."""
        stop_loss_indicators = [
            'stop_loss',
            'stopLoss',
            'stop-loss',
            'STOP_LOSS',
            'stopPrice',
        ]
        
        has_stop_loss = any(indicator in code for indicator in stop_loss_indicators)
        
        if not has_stop_loss:
            return False, "CRITICAL: No stop-loss mechanism found"
        
        has_stop_order = 'STOP_LOSS' in code or 'stopPrice' in code
        if not has_stop_order:
            return False, "CRITICAL: Stop-loss defined but not used in orders"
        
        return True, ""
    
    def _check_error_handling(self, code: str) -> Tuple[bool, str]:
        """Check if proper error handling is implemented."""
        if 'try:' not in code or 'except' not in code:
            return False, "CRITICAL: No error handling (try-except) found"
        
        network_exceptions = [
            'NetworkError',
            'RequestTimeout',
            'ExchangeError',
            'Exception',
        ]
        
        has_network_handling = any(exc in code for exc in network_exceptions)
        if not has_network_handling:
            return False, "CRITICAL: No network error handling found"
        
        return True, ""
    
    def _check_position_sizing(self, code: str) -> Tuple[bool, str]:
        """Check if position sizing is validated."""
        position_checks = [
            'position_size',
            'quantity',
            'amount',
            'balance',
        ]
        
        has_position_logic = any(check in code for check in position_checks)
        if not has_position_logic:
            return False, "WARNING: No position sizing logic found"
        
        has_validation = 'if' in code and any(
            check in code for check in ['>', '<', '>=', '<=']
        )
        if not has_validation:
            return False, "WARNING: Position size not validated"
        
        return True, ""
    
    def _check_rate_limiting(self, code: str) -> Tuple[bool, str]:
        """Check if rate limiting is handled."""
        rate_limit_indicators = [
            'rateLimit',
            'rate_limit',
            'sleep',
            'asyncio.sleep',
            'time.sleep',
            'RateLimitExceeded',
        ]
        
        has_rate_limiting = any(indicator in code for indicator in rate_limit_indicators)
        if not has_rate_limiting:
            return False, "WARNING: No rate limit handling found"
        
        return True, ""
    
    def _check_input_validation(self, code: str) -> Tuple[bool, str]:
        """Check if user inputs are validated."""
        if 'def ' not in code:
            return True, ""
        
        validation_patterns = [
            r'if\s+not\s+\w+:',
            r'if\s+\w+\s+is\s+None:',
            r'assert\s+',
            r'raise\s+ValueError',
            r'raise\s+TypeError',
        ]
        
        has_validation = any(
            re.search(pattern, code) for pattern in validation_patterns
        )
        
        if not has_validation:
            return False, "WARNING: No input validation found"
        
        return True, ""
    
    def _check_logging_security(self, code: str) -> Tuple[bool, str]:
        """Check if logging is implemented securely."""
        if 'logging' not in code and 'print' in code:
            return False, "RECOMMENDATION: Use logging instead of print statements"
        
        sensitive_in_logs = [
            r'log.*password',
            r'log.*secret',
            r'log.*api_key',
            r'print.*password',
            r'print.*secret',
        ]
        
        for pattern in sensitive_in_logs:
            if re.search(pattern, code, re.IGNORECASE):
                return False, "RECOMMENDATION: Sensitive data in logs detected"
        
        return True, ""
    
    def _check_type_hints(self, code: str) -> Tuple[bool, str]:
        """Check if type hints are used."""
        if 'def ' not in code:
            return True, ""
        
        has_type_hints = '->' in code or ': ' in code
        if not has_type_hints:
            return False, "RECOMMENDATION: Add type hints for better code safety"
        
        return True, ""
    
    def _check_async_pattern(self, code: str) -> Tuple[bool, str]:
        """Check if async/await pattern is used for API calls."""
        has_api_calls = any(
            keyword in code
            for keyword in ['fetch', 'create_order', 'cancel_order', 'exchange']
        )
        
        if has_api_calls:
            if 'async def' not in code or 'await' not in code:
                return (
                    False,
                    "RECOMMENDATION: Use async/await for better performance",
                )
        
        return True, ""


def generate_audit_report(audit_result: AuditResult) -> str:
    """
    Generate a human-readable audit report.
    
    Args:
        audit_result: Result of the audit
        
    Returns:
        Formatted report string
    """
    report = []
    report.append("=" * 60)
    report.append("SECURITY AUDIT REPORT")
    report.append("=" * 60)
    report.append(f"\nSecurity Score: {audit_result.security_score:.1f}/100")
    report.append(f"Status: {'✓ PASSED' if audit_result.passed else '✗ FAILED'}\n")
    
    if audit_result.critical_issues:
        report.append("\n🚨 CRITICAL ISSUES (Must Fix):")
        for issue in audit_result.critical_issues:
            report.append(f"  • {issue}")
    
    if audit_result.warnings:
        report.append("\n⚠️  WARNINGS (Should Fix):")
        for warning in audit_result.warnings:
            report.append(f"  • {warning}")
    
    if audit_result.recommendations:
        report.append("\n💡 RECOMMENDATIONS (Nice to Have):")
        for rec in audit_result.recommendations:
            report.append(f"  • {rec}")
    
    if audit_result.passed:
        report.append("\n✓ Code is ready for deployment!")
    else:
        report.append("\n✗ Fix critical issues before deployment!")
    
    report.append("\n" + "=" * 60)
    
    return "\n".join(report)
