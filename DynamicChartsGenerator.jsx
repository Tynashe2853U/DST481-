import React, { useState } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { Plus, Trash2, Download } from 'lucide-react';

const DynamicChartsGenerator = () => {
  const [encryptionData, setEncryptionData] = useState([
    { algorithm: 'SPECK 128', nano: 100000, micro: 100000 },
    { algorithm: 'SPECK 192', nano: 100000, micro: 98000 },
    { algorithm: 'SPECK 256', nano: 98000, micro: 97000 },
    { algorithm: 'AES 128', nano: 28000, micro: 27000 },
    { algorithm: 'ASCON 128', nano: 24000, micro: 24000 }
  ]);

  const [decryptionData, setDecryptionData] = useState([
    { algorithm: 'SPECK 128', nano: 100000, micro: 100000 },
    { algorithm: 'SPECK 192', nano: 95000, micro: 97000 },
    { algorithm: 'SPECK 256', nano: 93000, micro: 93000 },
    { algorithm: 'AES 128', nano: 15000, micro: 15000 },
    { algorithm: 'ASCON 128', nano: 23000, micro: 23000 }
  ]);

  const [memoryData, setMemoryData] = useState([
    { algorithm: 'AES', microRAM: 1500, microROM: 13000, nanoRAM: 1600, nanoROM: 11000 },
    { algorithm: 'SPECK', microRAM: 1200, microROM: 11000, nanoRAM: 1100, nanoROM: 9000 },
    { algorithm: 'ASCON', microRAM: 900, microROM: 16500, nanoRAM: 900, nanoROM: 1100 }
  ]);

  const [activeTab, setActiveTab] = useState('encryption');

  const addEncryptionRow = () => {
    setEncryptionData([...encryptionData, { algorithm: 'New Algorithm', nano: 0, micro: 0 }]);
  };

  const addDecryptionRow = () => {
    setDecryptionData([...decryptionData, { algorithm: 'New Algorithm', nano: 0, micro: 0 }]);
  };

  const addMemoryRow = () => {
    setMemoryData([...memoryData, { algorithm: 'New Algorithm', microRAM: 0, microROM: 0, nanoRAM: 0, nanoROM: 0 }]);
  };

  const deleteEncryptionRow = (index) => {
    setEncryptionData(encryptionData.filter((_, i) => i !== index));
  };

  const deleteDecryptionRow = (index) => {
    setDecryptionData(decryptionData.filter((_, i) => i !== index));
  };

  const deleteMemoryRow = (index) => {
    setMemoryData(memoryData.filter((_, i) => i !== index));
  };

  const updateEncryptionData = (index, field, value) => {
    const newData = [...encryptionData];
    newData[index][field] = field === 'algorithm' ? value : Number(value);
    setEncryptionData(newData);
  };

  const updateDecryptionData = (index, field, value) => {
    const newData = [...decryptionData];
    newData[index][field] = field === 'algorithm' ? value : Number(value);
    setDecryptionData(newData);
  };

  const updateMemoryData = (index, field, value) => {
    const newData = [...memoryData];
    newData[index][field] = field === 'algorithm' ? value : Number(value);
    setMemoryData(newData);
  };

  const exportData = () => {
    const data = {
      encryption: encryptionData,
      decryption: decryptionData,
      memory: memoryData
    };
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'chart-data.json';
    a.click();
  };

  return (
    <div className="w-full max-w-7xl mx-auto p-6 bg-gray-50">
      <div className="bg-white rounded-lg shadow-lg p-6 mb-6">
        <div className="flex justify-between items-center mb-6">
          <h1 className="text-3xl font-bold text-gray-800">Performance Charts Generator</h1>
          <button
            onClick={exportData}
            className="flex items-center gap-2 bg-green-600 text-white px-4 py-2 rounded-lg hover:bg-green-700 transition"
          >
            <Download size={20} />
            Export Data
          </button>
        </div>

        <div className="flex gap-2 mb-6 border-b">
          <button
            onClick={() => setActiveTab('encryption')}
            className={`px-6 py-3 font-semibold transition ${
              activeTab === 'encryption'
                ? 'border-b-2 border-blue-600 text-blue-600'
                : 'text-gray-600 hover:text-gray-800'
            }`}
          >
            Encryption
          </button>
          <button
            onClick={() => setActiveTab('decryption')}
            className={`px-6 py-3 font-semibold transition ${
              activeTab === 'decryption'
                ? 'border-b-2 border-blue-600 text-blue-600'
                : 'text-gray-600 hover:text-gray-800'
            }`}
          >
            Decryption
          </button>
          <button
            onClick={() => setActiveTab('memory')}
            className={`px-6 py-3 font-semibold transition ${
              activeTab === 'memory'
                ? 'border-b-2 border-blue-600 text-blue-600'
                : 'text-gray-600 hover:text-gray-800'
            }`}
          >
            Memory Usage
          </button>
        </div>

        {activeTab === 'encryption' && (
          <div>
            <div className="mb-4">
              <h2 className="text-xl font-bold mb-4">Encryption Throughput Data</h2>
              <div className="overflow-x-auto">
                <table className="w-full border-collapse">
                  <thead>
                    <tr className="bg-gray-100">
                      <th className="border p-2 text-left">Algorithm</th>
                      <th className="border p-2 text-left">Arduino Nano (bytes/s)</th>
                      <th className="border p-2 text-left">Arduino Micro (bytes/s)</th>
                      <th className="border p-2 text-center">Action</th>
                    </tr>
                  </thead>
                  <tbody>
                    {encryptionData.map((row, index) => (
                      <tr key={index} className="hover:bg-gray-50">
                        <td className="border p-2">
                          <input
                            type="text"
                            value={row.algorithm}
                            onChange={(e) => updateEncryptionData(index, 'algorithm', e.target.value)}
                            className="w-full px-2 py-1 border rounded"
                          />
                        </td>
                        <td className="border p-2">
                          <input
                            type="number"
                            value={row.nano}
                            onChange={(e) => updateEncryptionData(index, 'nano', e.target.value)}
                            className="w-full px-2 py-1 border rounded"
                          />
                        </td>
                        <td className="border p-2">
                          <input
                            type="number"
                            value={row.micro}
                            onChange={(e) => updateEncryptionData(index, 'micro', e.target.value)}
                            className="w-full px-2 py-1 border rounded"
                          />
                        </td>
                        <td className="border p-2 text-center">
                          <button
                            onClick={() => deleteEncryptionRow(index)}
                            className="text-red-600 hover:text-red-800"
                          >
                            <Trash2 size={18} />
                          </button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              <button
                onClick={addEncryptionRow}
                className="mt-4 flex items-center gap-2 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 transition"
              >
                <Plus size={20} />
                Add Row
              </button>
            </div>

            <div className="mt-8 bg-white p-4 rounded-lg border">
              <h3 className="text-lg font-bold mb-4">Encryption Throughput Chart</h3>
              <ResponsiveContainer width="100%" height={400}>
                <BarChart data={encryptionData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="algorithm" />
                  <YAxis />
                  <Tooltip />
                  <Legend />
                  <Bar dataKey="nano" fill="#4472C4" name="Arduino Nano Throughput (bytes/s)" />
                  <Bar dataKey="micro" fill="#ED7D31" name="Arduino Micro Throughput (bytes/s)" />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>
        )}

        {activeTab === 'decryption' && (
          <div>
            <div className="mb-4">
              <h2 className="text-xl font-bold mb-4">Decryption Throughput Data</h2>
              <div className="overflow-x-auto">
                <table className="w-full border-collapse">
                  <thead>
                    <tr className="bg-gray-100">
                      <th className="border p-2 text-left">Algorithm</th>
                      <th className="border p-2 text-left">Arduino Nano (bytes/s)</th>
                      <th className="border p-2 text-left">Arduino Micro (bytes/s)</th>
                      <th className="border p-2 text-center">Action</th>
                    </tr>
                  </thead>
                  <tbody>
                    {decryptionData.map((row, index) => (
                      <tr key={index} className="hover:bg-gray-50">
                        <td className="border p-2">
                          <input
                            type="text"
                            value={row.algorithm}
                            onChange={(e) => updateDecryptionData(index, 'algorithm', e.target.value)}
                            className="w-full px-2 py-1 border rounded"
                          />
                        </td>
                        <td className="border p-2">
                          <input
                            type="number"
                            value={row.nano}
                            onChange={(e) => updateDecryptionData(index, 'nano', e.target.value)}
                            className="w-full px-2 py-1 border rounded"
                          />
                        </td>
                        <td className="border p-2">
                          <input
                            type="number"
                            value={row.micro}
                            onChange={(e) => updateDecryptionData(index, 'micro', e.target.value)}
                            className="w-full px-2 py-1 border rounded"
                          />
                        </td>
                        <td className="border p-2 text-center">
                          <button
                            onClick={() => deleteDecryptionRow(index)}
                            className="text-red-600 hover:text-red-800"
                          >
                            <Trash2 size={18} />
                          </button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              <button
                onClick={addDecryptionRow}
                className="mt-4 flex items-center gap-2 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 transition"
              >
                <Plus size={20} />
                Add Row
              </button>
            </div>

            <div className="mt-8 bg-white p-4 rounded-lg border">
              <h3 className="text-lg font-bold mb-4">Decryption Throughput Chart</h3>
              <ResponsiveContainer width="100%" height={400}>
                <BarChart data={decryptionData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="algorithm" />
                  <YAxis />
                  <Tooltip />
                  <Legend />
                  <Bar dataKey="nano" fill="#4472C4" name="Arduino Nano Throughput (bytes/s)" />
                  <Bar dataKey="micro" fill="#ED7D31" name="Arduino Micro Throughput (bytes/s)" />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>
        )}

        {activeTab === 'memory' && (
          <div>
            <div className="mb-4">
              <h2 className="text-xl font-bold mb-4">Memory Usage Data</h2>
              <div className="overflow-x-auto">
                <table className="w-full border-collapse text-sm">
                  <thead>
                    <tr className="bg-gray-100">
                      <th className="border p-2 text-left">Algorithm</th>
                      <th className="border p-2 text-left">Micro RAM</th>
                      <th className="border p-2 text-left">Micro ROM</th>
                      <th className="border p-2 text-left">Nano RAM</th>
                      <th className="border p-2 text-left">Nano ROM</th>
                      <th className="border p-2 text-center">Action</th>
                    </tr>
                  </thead>
                  <tbody>
                    {memoryData.map((row, index) => (
                      <tr key={index} className="hover:bg-gray-50">
                        <td className="border p-2">
                          <input
                            type="text"
                            value={row.algorithm}
                            onChange={(e) => updateMemoryData(index, 'algorithm', e.target.value)}
                            className="w-full px-2 py-1 border rounded"
                          />
                        </td>
                        <td className="border p-2">
                          <input
                            type="number"
                            value={row.microRAM}
                            onChange={(e) => updateMemoryData(index, 'microRAM', e.target.value)}
                            className="w-full px-2 py-1 border rounded"
                          />
                        </td>
                        <td className="border p-2">
                          <input
                            type="number"
                            value={row.microROM}
                            onChange={(e) => updateMemoryData(index, 'microROM', e.target.value)}
                            className="w-full px-2 py-1 border rounded"
                          />
                        </td>
                        <td className="border p-2">
                          <input
                            type="number"
                            value={row.nanoRAM}
                            onChange={(e) => updateMemoryData(index, 'nanoRAM', e.target.value)}
                            className="w-full px-2 py-1 border rounded"
                          />
                        </td>
                        <td className="border p-2">
                          <input
                            type="number"
                            value={row.nanoROM}
                            onChange={(e) => updateMemoryData(index, 'nanoROM', e.target.value)}
                            className="w-full px-2 py-1 border rounded"
                          />
                        </td>
                        <td className="border p-2 text-center">
                          <button
                            onClick={() => deleteMemoryRow(index)}
                            className="text-red-600 hover:text-red-800"
                          >
                            <Trash2 size={18} />
                          </button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              <button
                onClick={addMemoryRow}
                className="mt-4 flex items-center gap-2 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 transition"
              >
                <Plus size={20} />
                Add Row
              </button>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mt-8">
              <div className="bg-white p-4 rounded-lg border">
                <h3 className="text-lg font-bold mb-4">Memory Used in Arduino Micro</h3>
                <ResponsiveContainer width="100%" height={300}>
                  <BarChart data={memoryData}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="algorithm" />
                    <YAxis />
                    <Tooltip />
                    <Legend />
                    <Bar dataKey="microRAM" fill="#4472C4" name="RAM Occupation (bytes)" />
                    <Bar dataKey="microROM" fill="#ED7D31" name="ROM Occupation (bytes)" />
                  </BarChart>
                </ResponsiveContainer>
              </div>

              <div className="bg-white p-4 rounded-lg border">
                <h3 className="text-lg font-bold mb-4">Memory Used in Arduino Nano</h3>
                <ResponsiveContainer width="100%" height={300}>
                  <BarChart data={memoryData}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="algorithm" />
                    <YAxis />
                    <Tooltip />
                    <Legend />
                    <Bar dataKey="nanoRAM" fill="#4472C4" name="RAM Occupation (bytes)" />
                    <Bar dataKey="nanoROM" fill="#ED7D31" name="ROM Occupation (bytes)" />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default DynamicChartsGenerator;