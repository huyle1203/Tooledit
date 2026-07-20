import React from 'react';

export default function PaymentModal({ isOpen, onClose, onConfirm }: any) {
  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
      <div className="bg-gray-800 rounded-xl p-8 max-w-md w-full mx-4">
        <h2 className="text-2xl font-bold text-center mb-6">Nạp tiền để dịch</h2>
        <p className="text-center mb-6">Bạn cần nạp ít nhất 500đ để dịch 1 phút video.</p>

        <div className="space-y-4">
          <button
            onClick={onConfirm}
            className="w-full py-3 bg-gradient-to-r from-red-600 to-purple-700 rounded-lg font-semibold hover:from-red-700 hover:to-purple-800 transition"
          >
            Nạp tiền ngay
          </button>
          <button
            onClick={onClose}
            className="w-full py-3 bg-gray-700 rounded-lg font-semibold hover:bg-gray-600 transition"
          >
            Hủy
          </button>
        </div>
      </div>
    </div>
  );
}
