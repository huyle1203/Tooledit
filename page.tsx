import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { api } from '@/lib/api';
import VideoPlayer from '@/components/VideoPlayer';
import PaymentModal from '@/components/PaymentModal';

export default function Home() {
  const [url, setUrl] = useState('');
  const [videoUrl, setVideoUrl] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');
  const [showPayment, setShowPayment] = useState(false);
  const router = useRouter();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!url) return;

    try {
      setIsLoading(true);
      const response = await api.post('/translate', { bilibili_url: url });
      setVideoUrl(response.data.video_url);
      setShowPayment(true);
    } catch (err) {
      setError('Không thể xử lý video. Vui lòng nạp tiền hoặc kiểm tra link.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-900 to-red-900 text-white">
      <div className="container mx-auto px-4 py-12">
        <div className="max-w-4xl mx-auto">
          <h1 className="text-5xl font-bold text-center mb-12 gradient-text">
            AutoSubVN - Dịch Phim Tự Động
          </h1>

          <div className="bg-gray-800/50 backdrop-blur-lg rounded-xl p-8 border border-purple-600">
            <form onSubmit={handleSubmit} className="space-y-6">
              <div>
                <label className="block text-lg mb-2">Dán link Bilibili</label>
                <input
                  type="text"
                  value={url}
                  onChange={(e) => setUrl(e.target.value)}
                  placeholder="https://www.bilibili.com/video/BV..."
                  className="w-full p-4 rounded-lg bg-gray-700 border border-purple-600 text-white focus:outline-none focus:ring-2 focus:ring-red-500"
                />
              </div>

              <button
                type="submit"
                disabled={isLoading}
                className="w-full py-4 bg-gradient-to-r from-red-600 to-purple-700 rounded-lg font-semibold hover:from-red-700 hover:to-purple-800 disabled:opacity-50 transition-all"
              >
                {isLoading ? 'Đang xử lý...' : 'Dịch Phim'}
              </button>

              {error && <p className="text-red-400">{error}</p>}
            </form>
          </div>

          {videoUrl && (
            <div className="mt-12">
              <h2 className="text-2xl font-semibold mb-4">Kết quả dịch</h2>
              <VideoPlayer videoUrl={videoUrl} />
            </div>
          )}
        </div>
      </div>

      <PaymentModal
        isOpen={showPayment}
        onClose={() => setShowPayment(false)}
        onConfirm={() => router.push('/payment')}
      />
    </div>
  );
}
